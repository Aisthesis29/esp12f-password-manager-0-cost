#note perchè inizia a diventare complicato:
#nella scrittura del file di persistenza controlla per la specifica prima stringa WARNING, EXPERIMENTAL VERSION
#quindi se tolto potrebbe esplodere(in teoria no but idk, al non riscrive la prima categoria se viene cancellata in teoria)
#
#
import tkinter
from tkinter import ttk
import paho.mqtt.client as client
from time import sleep as s
import time
import base64
from Crypto.Cipher import AES
import binascii
import re
import sys
from pathlib import Path



#binary_bytes = b'L\xad-\xa0\x11\xdf'  # Example binary bytes

# Convert binary bytes to hexadecimal string

key = binascii.unhexlify(key_value)
IV= 16 * b'\x00' 
binascii.hexlify(IV).upper()
#encryptor = AES.new(key, AES.MODE_CBC, IV=IV)
encryptor = AES.new(key, AES.MODE_ECB)

f=tkinter.Tk()
f.title("App")
f.geometry("800x500")

f.minsize(width=400, height=250)
f.rowconfigure(0,weight=7) ###############################################################################################################################è qui che si modificano i pesi dell'interfaccia
f.rowconfigure(1,weight=1)
f.rowconfigure(2,weight=1)
f.columnconfigure(0,weight=3)
f.columnconfigure(1,weight=1)
frame1 = tkinter.LabelFrame(f, text="message", bg="black",fg="white") #message
frame1.grid(row=0, column=0,sticky="nsew")
frame2 = tkinter.LabelFrame(f, text="topic", bg="black",fg="white")#topic
frame2.grid(row=0, column=1,sticky="nsew")
frame4= tkinter.LabelFrame(f,bg="black",fg="white",bd=0) #state
frame4.grid(row=1, column=0,columnspan=2,sticky="nsew")
frame3 = tkinter.LabelFrame(f, text="command", bg="black",fg="white") #command
frame3.grid(row=2, column=0,columnspan=2,sticky="nsew")

div=3.5
div2=3.5
i=1
windowWidth = f.winfo_reqwidth()
windowHeight = f.winfo_reqheight()
positionRight = int(f.winfo_screenwidth()/div - windowWidth/div)
positionDown = int(f.winfo_screenheight()/div2 - windowHeight/div2)
f.geometry("+{}+{}".format(positionRight, positionDown))


def find_previous_pattern(event):
    global testo
    index = testo.index(tkinter.CURRENT)  # Get the index of the character clicked
    while index!='1.0':
       # print("ciao")
        
        if testo.get(index) == '[':  # Check if the character is '['
            line_start = testo.index(f"{index} linestart")
            adjusted_line_start = testo.index(f"{line_start} - 1c")
            #print("linestart"+line_start)
            #print("indexfoundat"+index)
            if testo.get(adjusted_line_start, line_start) == '\n':
                #print(testo.get(index))
                match = re.search(r'\[(\d+)\]', testo.get(index, float(index)+5))  # Search for a number inside square brackets '[number]'
                if match:
                    undoxor(match.group(1))
                    return
        index = testo.index(f"{index} -1c")  # Move to the previous character
        
def protocolstart(mode):
    #print("test")
    statetesto.config(state="normal")
    topictesto.config(state='normal')
    statetesto.delete('1.0', tkinter.END)
    statetesto.insert("end","\nstatus: enter your commands here")
    statetesto.tag_add("green",'1.0',tkinter.END)
    statetesto.tag_configure("green", foreground="#2cff00")
    statetesto.config(state="disabled")
    topictesto.insert("end","encrypted comunication\n\n commands:\n see_all\n /edit\n /add\n /del")

    try:
                    mqtt_client.connect(broker_host, broker_port)
                    mqtt_client.subscribe(ricezionedati)
                   
                    mqtt_client.on_message = on_message
                    mqtt_client.on_connect = on_connect
                    mqtt_client.on_disconnect = on_disconnect
                    mqtt_client.loop_start()
                    #mqtt_client.publish(inviodati,"see_all")
                    #time.sleep(0.5)
                    #mqtt_client.publish(inviodati,"dummy")
                    
                    #statetesto.delete('1.0', tkinter.END)
                    #statetesto.insert(1.0,"\nstatus:")
                    #print("connect2")
                    #topictesto.insert("end","\nreceiving on:"+ricezionedati)
                   # i=i+1
    except:
                    print("male")
                    """
                    statetesto.delete('1.0', tkinter.END)
                    statetesto.insert(1.0,"\nstatus:mqtt failed to load.")
                    statetesto.tag_add("blue",'1.0',tkinter.END)
                    statetesto.tag_configure("blue", foreground="blue")
    """
    statetesto.config(state="disabled")
    topictesto.config(state="disabled")
    if mode==1:
        print("mode=1")
        connectionstate.config(state="normal")
        connectionstate.delete('1.0', tkinter.END)
        connectionstate.insert("end","no connection")
        connectionstate.config(state="disabled")
        
position=0
def frecciasu(event):
    global position
    global listamessaggi
    if position!=0:
        position-=1
    casella.delete("1.0", tkinter.END)
    casella.insert("end",listamessaggi[position])
    #casella.see("end")
    casella.see("end")
    #print(position)
    return 'break'  # Prevent tkinter from processing the arrow key event further (genius line from chat gpt)
    #print(listamessaggi[position])
def frecciagiu(event):
    global position
    global listamessaggi
    if len(listamessaggi)==position:
        pass
    elif len(listamessaggi)==position+1:
        #position=len(listamessaggi)-1
        casella.delete("1.0", tkinter.END)
        position+=1
    else:
        position+=1
        casella.delete("1.0", tkinter.END)
        casella.insert("end",listamessaggi[position])
        casella.see("end")
    #print(position)
listamessaggi=[]

def addlista():
    global listamessaggi
    global position
    listamessaggi.append(casella.get("1.0", "end-1c"))
    #print(listamessaggi)
    position=len(listamessaggi)
def invio(event):
    if not (event.state & (1)):
        #print("non premuto")
        addlista()
        global i
        global inviodati
        global contatoreNomi
        #global arrayNumerialreadyXorrati
        #global key
        
        if(True):
            dato=casella.get("1.0", "end-1c")
            if dato=="logout":
                mqtt_client.loop_stop()
                protocolstart(0)
                
                connectionstate.config(state="normal")
                connectionstate.delete('1.0', tkinter.END)
                connectionstate.insert("end","disconnected\n")
                connectionstate.tag_add("red",'1.0',tkinter.END)
                connectionstate.tag_configure("red", foreground="red")
                connectionstate.config(state="disabled")

                casella.delete("1.0", tkinter.END)

                topictesto.config(state="normal")
                topictesto.delete('1.0', tkinter.END)
                topictesto.config(state="disabled")
                i=1
            elif dato=="see_all":
                print("see all detectato")
                contatoreNomi=1
                #arrayNumerialreadyXorrati.clear()
                testo.config(state="normal")
                testo.delete("1.0","end")
                testo.insert("end","message sent:"+dato+"\n")
                testo.see(tkinter.END)

                casella.delete("1.0", tkinter.END)
                dato= dato.encode("utf-8")
                dato=pad(dato)
                dato = encryptor.encrypt(dato)
                mqtt_client.publish(inviodati,dato)
                #mqtt_client.publish(inviodati,"dummy")
            elif dato=="clear":
                testo.config(state="normal")
                casella.delete("1.0", tkinter.END)
                testo.delete("1.0", tkinter.END)
            elif dato.isdigit():
                undoxor(dato)
            else:
                #print("dato normale")
                testo.config(state="normal")
                testo.insert("end","message sent:"+dato+"\n")
                testo.see(tkinter.END)

                casella.delete("1.0", tkinter.END)
                dato= dato.encode("utf-8")
                dato=pad(dato)
                dato = encryptor.encrypt(dato)
                mqtt_client.publish(inviodati,dato)
            

                
                    
                testo.config(state="disabled")
            return 'break' # OBBLIGATORIO PER EVITARE CHE IL COMANDO DI INVIO VENGA LETTO COME PRIMO COMANDO PER IL PROSSIMO MESSAGGIO!!!!
    #else: #this code is redundant if using a Text object instead of an Entry one
        #casella.insert("end","\n")

def pad(data):
    block_size = 16
    padding = block_size - len(data) % block_size
    return data + bytes([0] * padding) #ascii value of space=32, value of terminator ch.=0


#frame1
frame1.rowconfigure(0, weight=1)
frame1.columnconfigure(0, weight=1)
frame1.grid_propagate(False)
testo=tkinter.Text(frame1,background="black",fg="white",font="10",bd=0)
testo.bind('<Button-1>',find_previous_pattern)
testo.grid(row=0,column=0,sticky="nesw")
testo.config(state="disabled")

#frame2
frame2.rowconfigure(0, weight=4)
frame2.rowconfigure(1, weight=1)
frame2.columnconfigure(0, weight=1)
frame2.grid_propagate(False)
connectionstate= tkinter.Text(frame2,background="black",fg="white",font="10",bd=0)
connectionstate.grid(row=0,column=0,sticky="nesw")
topictesto= tkinter.Text(frame2,background="black",fg="white",font="10",bd=0)
topictesto.grid(row=1,column=0,sticky="nesw")
connectionstate.config(state="disabled")
topictesto.config(state="disabled")

#frame3
frame3.rowconfigure(0, weight=1)
frame3.columnconfigure(0, weight=1)
casella=tkinter.Text(frame3,font=("10"),background="black",fg="white",bd=0,insertbackground="white")
casella.bind('<Return>', invio)
casella.bind('<Up>',frecciasu)
casella.bind('<Down>',frecciagiu)
#casella.bind('<Button-1>',but)
frame3.grid_propagate(False)
#casella.config(state="disabled")
casella.focus_set()
casella.grid(row=0,column=0,columnspan=10,sticky="nesw") #grid

#frame4
frame4.rowconfigure(0, weight=1)
frame4.columnconfigure(0, weight=1)
frame4.grid_propagate(False)
statetesto= tkinter.Text(frame4,background="black",fg="white",font="10",bd=0)
statetesto.grid(row=0,column=0,sticky="nswe")
statetesto.config(state="disabled")

#######################mqtt inizio
usernameclient=str(time.time())+"togliti"
broker_port=1883
broker_host=your_broker
mqtt_client = client.Client(client_id=usernameclient,clean_session=True, userdata=None, protocol=client.MQTTv31)
#mqtt_client = mqtt.Client(client_id=usernameclient, clean_session=True, userdata=None, protocol=mqtt.MQTTv311)
ricezionedati=your_topic_recv
inviodati=your_topic_send
#key=b'qv2pjAaKwWR96rwjdtegJTob29txsmPn4PMnLLsDoqE='

def on_connect(client, userdata, rc, *args):
    if rc.get('session present') == 0:
        connectionstate.config(state="normal")
        connectionstate.delete('1.0', tkinter.END)
        connectionstate.insert("end","connected.")
        connectionstate.tag_add("green",'1.0',tkinter.END)
        connectionstate.tag_configure("green", foreground="#2cff00")
        connectionstate.config(state="disabled")
        dato=pad("see_all".encode("utf-8"))
        dato = encryptor.encrypt(dato)
        mqtt_client.publish(inviodati,dato)

        file_path = Path("passwords.txt")

        if file_path.is_file():
            print("File exists")
        else:
            with open('passwords.txt', 'w') as file:
              file.write("New content here.\n")  # File is automatically closed after this block
              print("file creato con successo")
def on_disconnect(client, userdata, rc):
    if rc != 0:
        connectionstate.config(state="normal")
        connectionstate.delete('1.0', tkinter.END)
        connectionstate.insert("end","connection lost. reconnecting")
        connectionstate.tag_add("yellow",'1.0',tkinter.END)
        connectionstate.tag_configure("yellow", foreground="yellow")
        connectionstate.config(state="disabled")
def on_message(client, userdata, message):
        testo.config(state="normal")
        try:            
            mz=message.payload       
            mz1=base64.b64decode(mz)
            hex_string = binascii.hexlify(mz).decode('utf-8')
            msgAES=encryptor.decrypt(mz1).decode()
            #append to file.
            with open("passwords.txt", 'r') as file:
                    contents = file.read()

            searchMsgAes=msgAES.splitlines()[0]
            if(searchMsgAes=="WARNING, EXPERIMENTAL VERSION"):
                        searchMsgAes=msgAES.splitlines()[2]

            #print(searchMsgAes)
            # If the message is not present, append it
            if searchMsgAes not in contents:
                with open("passwords.txt", 'a') as file:
                   #print("written file x")
                    file.write(msgAES)

            #this line modifies the data with the XOR whenever a '\t' is present
            msgAES=modify_lines(msgAES)
            #stampa solo il primo "message received", val=2 perchè c'è gia una interazione iniziale da considerare
            if(contatoreNomi>2): 
                testo.insert("end",msgAES)
            else:
                testo.insert("end","message received:\n"+msgAES)
        except Exception as e:
            print("An error occurred:", e)
            testo.insert("end","DATA NOT AES-READABLE\n")
        testo.see(tkinter.END)
        testo.config(state="disabled")
def loopexit():
        #da tenere in cima altrimenti causa un memory leak in windows lol. questo però causa che con l'idle non si riesce a chiudere con la x, tutto normale. circa.
        sys.exit(0)
        f.quit()
        f.destroy()
        mqtt_client.disconnect()
        mqtt_client.loop_stop()
#######################mqtt fine
#testo.configure(state='disabled')
contatoreNomi=1
specialChar=chr(160)
def modify_lines(string):
    global contatoreNomi
    #contatoreNomi=1
    lines = string.split('\n')
    testo='';
    for line_nth in lines:
        
        #print(line_nth)
        if line_nth.startswith('\t'):
         #   print("ciao")
            bytes1=line_nth[1:].encode()
            length = len(bytes1)

# Create a byte string of 1s with the same length
            bytes1_of_ones = bytes([1] * length)
            result_bytes = bytes(a ^ b for a, b in zip(bytes1, bytes1_of_ones))

# Convert bytes back to string
            result_string = result_bytes.decode()
            line_nth=result_string
            testo=testo+'\t'+line_nth+"\n"
        elif line_nth.startswith('/'):
            testo=testo+"["+str(contatoreNomi)+"]"+specialChar+line_nth[1:]+"\n"
            contatoreNomi+=1
        else:
            testo=testo+line_nth+"\n"
       # for i in range(255):
        #    char = chr(i)
         #   testo+="char value="+str(i)+", "+char+"\n"
            
    return testo;

def undoxor(number):
    #print("numero="+str(number))
        #print("xorring")
        
        global testo
        global casella
        scroll_pos = testo.yview()[0]
        testo.config(state="normal")
        #testo.insert("end","message sent:"+dato+"\n")
        testoCompleto=testo.get("1.0", tkinter.END)
        lines=testoCompleto.splitlines()
        testoCompleto=""
        in_block = False
        #re.search("["+number+"]",testoCompleto)
        for line in lines:
            if line.startswith("["+number+"]"+specialChar):
                # Start of the block
                in_block = True
            elif line.startswith("["+str(int(number)+1)+"]"+specialChar):
                # End of the block
                in_block = False
            elif in_block and line.startswith('\t'):
                bytes1=line[1:].encode()
                length = len(bytes1)
            # Create a byte string of 1s with the same length
                bytes1_of_ones = bytes([1] * length)
                result_bytes = bytes(a ^ b for a, b in zip(bytes1, bytes1_of_ones))

    # Convert bytes back to string
                line = ""+result_bytes.decode()
                # Line with \t in the block
                #block_lines.append(line)
            elif line.startswith("message received"): #utilizzato per discriminare quando resettare la ricerca del blocco corretto(da number a number+1)
                in_block=False
            testoCompleto+=line+"\n"
            
        casella.delete("1.0", tkinter.END)
        testo.delete("1.0", tkinter.END)
        testo.insert("end",testoCompleto[:-1])
        testo.yview_moveto(scroll_pos)
        #testo.see(tkinter.END) # usato per scrollare
        testo.config(state="disabled")
        
protocolstart(1)
f.protocol("WM_DELETE_WINDOW", loopexit)
f.mainloop()


