#Imports...

from tkinter import *
from tkinter.ttk import *
from tkinterweb import HtmlFrame
import subprocess

#Vars...

curl = "https://www.google.com"
opt = ["Duckduckgo", "Google", "Bing", "Yahoo"]
duckduckgo = "https://www.duckduckgo.com/?q="



#Text Documents...

with open("settings.txt", "r") as settingsraw:
    setting = settingsraw.read()
    settings = setting.splitlines()
    check_engine = settings[1]
    check_setup = settings[2]
#Startup...



if check_setup == "check_setup = True":
   subprocess.run("python3 setup.py")
   

if check_engine == "search_engine = google;":
  curl = "https://www.google.com/"
elif check_engine == "search_engine = duckduckgo;":
  curl = "https://www.duckduckgo.com/"
elif check_engine == "search_engine = bing_microsoft":
  curl = "https://www.bing.com/"
elif check_engine == "search_engine = yahoo":
  curl = "https://www.yahoo.com/"







#Functions...
def getsearch(query):
    if check_engine == "search_engine = google;":
        curl = google_search.get_search_url(query)
    elif check_engine == "search_engine = duckduckgo;":
        nesd = query.replace(" ", "+")
        curl = f"{duckduckgo}{nesd}"
    elif check_engine == "search_engine = bing_microsoft":
        curl = bing_search.get_search_url(query)
    elif check_engine == "yahoo":
        curl = yahoo_search.get_search_url(query)
def search(zhrrpspfpsdf):
    frame.load_website(curl)
def reload():
    curl = url_bar.get()
    frame.load_url(curl)
def sbar_search(sdfasdfasdf):
    search = s_bar.get()
    getsearch(query=search)
    frame.load_website(curl)
main = Tk()
main.geometry("1000x500")
main.title("UltiSearch")
top = Frame(main)
top.pack(anchor=N, side=TOP)
settings_icon = PhotoImage(file="settings.gif")
settings_main = settings_icon.subsample(1,1)


back = Button(top, text="←")
back.pack(anchor="n", padx=3, side=LEFT)


fore = Button(top,text="→")
fore.pack(anchor="n", padx=1, side=LEFT)


reload = Button(top, text="↻", command=reload)
reload.pack(anchor="n", padx=1, side=LEFT)



setting_access = Button(top, image=settings_main, width=2)
setting_access.pack(anchor="n", side=RIGHT)


s_bar = Entry(top,font=("sans_serif", 12), width=55)
s_bar.bind("<Return>", sbar_search)
s_bar.pack(side=RIGHT, anchor="n", padx=10)
frame = HtmlFrame(main)
frame.load_website(curl)

url_bar = Entry(top,font=("sans_serif", 12), width=124)
url_bar.bind("<Return>", search)
url_bar.insert(0, curl)
url_bar.pack(side=RIGHT, anchor="n", padx=5)
frame.pack(fill=BOTH, expand=True) 











main.mainloop()