import tkinter as tk
def calculate():

	start = start_station.get()
	stop = stop_station.get()

	card = metrocard.get()
	offpeak = offpeakhours.get()

	if start in line1:
		start_line = line1
	else:
		start_line = line2
	if stop in line1:
		stop_line = line1
	else:
		stop_line = line2
	if start_line is stop_line:
		n_stops = abs(start_line.index(start) - start_line.index(stop))
	else:
		n_stops = start_line.index(start) - start_line.index('Bulldog')
		n_stops = abs(n_stops) + abs(stop_line.index('Bulldog') - stop_line.index(stop))
	
	fare = n_stops*20
	farelabel.configure(text = 'FARE = INR ' + str(fare))

	dct = 0
	dct = 0.1 *card*fare
	dct = dct+0.05*offpeak*(fare-dct)
	fare = fare-dct
	farelabel.configure(text = 'FARE = INR ' + str(fare))


window = tk.Tk()
window.title("WiByte Metro Map")
window.configure(bg='Darkgreen')
window.geometry("600x600+10+0")  

c = tk.Canvas(window, width = 550, height=500)
c.pack()

line1 = ['Golden Retriever', 'German Shepherd', 'Beagle', 'Pug', 'Bulldog', 'Daschund', 'Chihuahua']

x_s = 50
y_s = 200
d_stn = 70
r_stn = 6

for stn in line1:
    if stn != line1[-1]:
	    c.create_line(x_s, y_s, x_s + d_stn, y_s, fill = 'DarkOrange')
    c.create_oval(x_s - r_stn, y_s - r_stn, x_s + r_stn, y_s + r_stn, fill = 'DarkOrange')
    c.create_text(x_s, y_s + 30, text = stn, fill = 'DarkOrange', font = ('Helvetica 6 bold'))
    x_s = x_s + d_stn

line2 = ['American Shorthair', 'Maine Coon', 'Persian', 'Siamese','Ragdoll', 'Abysinnian', 'British Shorthair' ]

x_s = 330
y_s = 40
d_stn = 70
r_stn = 6

for stn in line2:
	if stn != line2[-1]:
		c.create_line(x_s, y_s, x_s, y_s + d_stn, fill = 'blue')
	c.create_oval(x_s - r_stn, y_s - r_stn, x_s + r_stn, y_s + r_stn, fill = 'blue')
	c.create_text(x_s + 40, y_s, text = stn, fill = 'blue', font = ('Helvetica 6 bold'))
	y_s = y_s + d_stn


line2.insert(3, 'Bulldog')
all_stations = line1  + line2
all_stations.remove('Bulldog')
print(all_stations)

c.create_text(30, 250, text='Start')
start_station = tk.StringVar()
drop_start = tk.OptionMenu(window, start_station, *all_stations)
drop_start.place(x = 30, y = 270)

c.create_text(240, 250, text='Stop')
stop_station = tk.StringVar()
drop_stop = tk.OptionMenu(window, stop_station, *all_stations)
drop_stop.place(x = 240, y = 270)

metrocard = tk.IntVar()
c1 = tk.Checkbutton(window, text = 'MetroCard Holder', variable = metrocard, onvalue = 1, offvalue = 0)
c1.place(x = 50, y=400)

offpeakhours = tk.IntVar()
c2 = tk.Checkbutton(window, text = 'Off Peak Hours', variable = offpeakhours, onvalue = 1, offvalue = 0)
c2.place(x = 50, y=420)

button = tk.Button(text="Calculate Fare", command = calculate)
button.pack()

farelabel = tk.Label(window, text='FARE = ', font = ('Helvetica 12 bold'))
farelabel.pack() 
tk.mainloop()
