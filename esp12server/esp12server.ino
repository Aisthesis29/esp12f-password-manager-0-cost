#include "arduino_base64.hpp"
#include <Crypto.h>
#include <AES.h>
#include <string.h>
#include "core_esp8266_features.h"
#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClient.h>
//#include <PubSubClient.h> gia inclusa in espMQTTclient
#include <EspMQTTClient.h>
#include <FS.h>

//#include <EEPROM.h>
//#define EEPROM_SIZE 4096*4 //questo x4 è causato dal fatto che ho alterato la libreria EEPROM.cpp | EDIT: per massimizzare lo spazio ho deciso di usare SPIFFS (FS.h)
static const char* mqtt_server = your_broker;

WiFiClient espClient;
PubSubClient client(espClient);
const char* subtopic = your_topic_recv;
const char* outTopic = your_topic_send;
const char* ssid = your_ssid;
const char* password = your_pwd;
String payloadToSend = "";
byte key[16] = { your_key };
AES128 aes128;

bool edit = false;
bool add = false;
bool remove1 = false;
bool see_all = false;
long ms = 0;
bool lampeggioFast = false;
bool inviodati = false;

char* topic;
byte* payload;
unsigned int length;
void callback(char* topic_raw, byte* payload_raw, unsigned int length_raw) {
  lampeggioFast = true;
  inviodati = true;



  if (topic != nullptr) {
    delete[] topic;
  }
  if (payload != nullptr) {
    delete[] payload;
  }

  // Allocate memory for global_topic and copy contents
  topic = new char[strlen(topic_raw) + 1];  // +1 for null terminator
  strcpy(topic, topic_raw);

  // Allocate memory for global_payload and copy contents
  payload = new byte[length_raw];
  memcpy(payload, payload_raw, length_raw);

  // Update global_length
  length = length_raw;
}
void padding_script(int length) {
  int block_size = 16;
  int padding = block_size - length % block_size;
  //Serial.println("padnumber="+String(padding));
  for (int i = 0; i < padding; i++)
    payloadToSend += (char)0;  //ascii value of space=32, value of terminator ch.=0 (same code in python, made by chatpgt)
}

void reconnect() {
  while (!client.connected()) {
    Serial.print("Attempting MQTT connection...");
    // Attempt to connect
    String clientId = "ESP32Client";
    clientId += String(random(0xffff), HEX);
    if (client.connect(clientId.c_str())) {
      //Serial.println("connected");
      // ... and resubscribe
      client.subscribe(subtopic);
    } else {
      Serial.print("failed, rc=");
      Serial.print(client.state());
      Serial.println(" try again in 5 seconds");
      // Wait 5 seconds before retrying
      delay(5000);
    }
  }
}

void init_spiffs() {
  if (!SPIFFS.begin()) {
    //Serial.println("Failed to mount file system");
    return;
  }
}
void init_wifi() {
  //Serial.println("Connecting");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  //Serial.println("");
  Serial.print("Connected to WiFi network with IP Address: ");
  //Serial.println(WiFi.localIP());
}
void init_mqtt() {
  client.setBufferSize(4196 * 10);  //fondamentale, valore massimo di pacchetto che si può inviare (dovrebbe essere 65535 ma in realtà non è così, già 4196*12 è troppo )

  client.setServer(mqtt_server, 1883);
  client.setCallback(callback);
  client.subscribe(subtopic);
  reconnect();
}



uint8_t counterLampeggio = 3;
void ledblinking() {
  if (lampeggioFast) {
    if (millis() - ms >= 90) {
      digitalWrite(LED_BUILTIN, !digitalRead(LED_BUILTIN));
      ms = millis();
      counterLampeggio--;
    }
    if (counterLampeggio == 0) {
      counterLampeggio = 3;
      lampeggioFast = false;
    }
  } else if (millis() - ms >= 1000) {
    digitalWrite(LED_BUILTIN, !digitalRead(LED_BUILTIN));
    ms = millis();
  }
}





void gestionemessaggio() {
  inviodati = false;
  int iterazioni = length / 16;
  if (length % 16) {
    //Serial.println("\nERRORE FORMATTAZIONE MESSAGGIO");
    return;
  }
  for (int i = 0; i < iterazioni; i++) {
    aes128.decryptBlock(payload + i * 16, payload + i * 16);
  }
  String msg = "";
  for (int i = 0; i < length; i++) {
    if (payload[i] != 0)  //carattere che ho messo per paddare la cifratura a 16byte
      msg += (char)payload[i];
  }
  //a questo punto il msg è il messaggio completo, rimosso di padding////////////////////////////////


  if (msg == "see_all") {
    see_all = true;
    Serial.println("see all activated");
  }
  //MANDATORIO che questo codice stia in questa posizione, altrimenti esplode
  short startPosition = 0;
  String EDIT = msg.substring(0, 6);
  String ADDDEL = msg.substring(0, 5);
  if (EDIT == "/EDIT " || EDIT == "/edit ") {
    startPosition = 6;
    edit = true;
    //Serial.println("edit mode");
  }
  if (ADDDEL == "/ADD " || ADDDEL == "/add ") {
    startPosition = 5;
    add = true;
    //Serial.println("add mode");
  }
  if (ADDDEL == "/DEL " || ADDDEL == "/del ") {
    //Serial.println(msg.substring(0,5));
    startPosition = 5;
    remove1 = true;
    //Serial.println("remove mode");
  }




  Serial.print("After Dencryption mqtt[" + String(msg.length()) + "]:");
  Serial.println(msg);
  const char* pattern = "\n";
  char* found = strstr(msg.c_str(), pattern);
  int endPosition = found - msg.c_str();                        //represents the index of the start of the pattern
  String fileName = msg.substring(startPosition, endPosition);  //name of the email or similar is also name of the file
  String password = msg.substring(endPosition + 1, msg.length());
  //precisione da fare: se la formattazione non è valida e non compare ": " fa robe strane coi null pointer ma in sostanza crea il file con nulla dentro
  //fix di sopra
  if (found == NULL) fileName = msg.substring(startPosition, msg.length());
  ;
  if (edit) {
    edit = false;
    if (SPIFFS.exists("/" + fileName)) {
      File file = SPIFFS.open("/" + fileName, "w");
      if (file) {
      } else {
        Serial.print("fail apertura file");
        return;
      }
      file.print(password);
      file.close();
    } else {
      //Serial.print("file non trovato. errore edit");
      return;
    }
  }


  else if (add) {
    add = false;
    if (!SPIFFS.exists("/" + fileName)) {
      File file = SPIFFS.open("/" + fileName, "w");
      if (file) {
      } else {
        //Serial.print("fail apertura file");
        return;
      }
      file.print(password);
      file.close();
    } else {
      //Serial.print("file TROVATO. errore add");
      return;
    }


  } else if (remove1) {
    remove1 = false;
    //Serial.println(fileName);
    if (SPIFFS.remove("/" + fileName)) {  //msg used instead of "filename" because the latter one is valid only if ": " is present in msg
      //Serial.println("File deleted successfully");
    } else {
      //Serial.println("Failed to delete file");
    }

  } else if (see_all) {
    see_all = false;
    Dir dir = SPIFFS.openDir("/");
    payloadToSend = "WARNING, EXPERIMENTAL VERSION\n\n";





    int base64len;
    int newLenDiv16;
    int newLen;
    int len;
    msg.remove(0);
    while (dir.next()) {
      //  Serial.print(dir.fileName());
      //  payloadToSend+=(char)1;
      payloadToSend += dir.fileName();
      payloadToSend += "\n\n";
      payloadToSend += "\t";
      File file = dir.openFile("r");
      ////Serial.print(": ");
      while (file.available()) {
        char c;
        c = file.read();
        payloadToSend += c;
        if (c == '\n')
          payloadToSend += "\t";
        // //Serial.write(file.read());
      }
      payloadToSend += "\n\n";



      file.close();

      Serial.println(payloadToSend);
      len = payloadToSend.length();
      Serial.println("payload length=" + String(len));
      padding_script(len);              // script fatto per paddare il payload con caratteri terminatori
      newLen = payloadToSend.length();  //ora la length dovrebbe essere multiplo di 16 e tutto dovrebbe funzionare per il protocollo AES

      newLenDiv16 = newLen / 16;

      byte buffer[newLen];
      for (int i = 0; i < newLenDiv16; i++) {
        aes128.encryptBlock(buffer + i * 16, (byte*)payloadToSend.c_str() + i * 16);
      }
      payloadToSend.remove(0);  //questo serve per evitare di pensare
      base64len = base641::encodeLength(newLen); //se questa stringa non funziona cambiare il namespace dell'.hpp e relative funzioni dell'.cpp del base64 encoder(prima lib)
      char output[base64len];
      base641::encode(buffer, newLen, output);
      //for (int i = 0; i < newLen; i++) {//Serial.print(buffer[i], HEX);//Serial.print(" ");}
      Serial.println("size of output (base64) string:" + String(base64len));  //il valore del base64 è circa 1.5 superiore del messaggio originale
      client.publish(outTopic, output);
    }

    // payloadToSend.remove(0); //NON TOGLIERE SERVE ANCHE QUI PER RESETTARE A OGNI CHIAMATA DI SEE_ALL
  }


  // timePause=1000;
}

void setup() {
  pinMode(LED_BUILTIN, OUTPUT);
  init_spiffs();
  Serial.begin(9600);
  WiFi.begin(ssid, password);
  WiFi.setOutputPower(0);
  digitalWrite(LED_BUILTIN, HIGH);
  init_wifi();
  init_mqtt();
  aes128.setKey(key, 16);  // Setting Key for AES*/
  //WiFi.forceSleepBegin();
  // delay(10);
}
void loop() {
  ledblinking();
  if (inviodati) {
    gestionemessaggio();
  }
  if (!client.connected()) reconnect();
  client.loop();  //serve per mantere la connessione attiva al broker.

  delay(2);
}
