import tkinter as tk

window = tk.Tk()
window.title("Calculator")
window.geometry("300x300")
window.resizable(0, 0)

def press_num(num):
  text_in_box = entr_label.cget('text')
  entr_label.configure(text = text_in_box + str(num))

def press_op(operator):

  text_in_box = entr_label.cget('text')
  text_in_expr = expression.cget('text')
  
  expression.configure(text = text_in_expr + text_in_box + operator)
  entr_label.configure(text = '')

def press_C():
  expression.configure(text = '')
  entr_label.configure(text = '')

def press_eq():

  text_in_box = entr_label.cget('text')
  text_in_expr = expression.cget('text')

  expression.configure(text = text_in_expr + text_in_box + ' = ')

  try:
    result = eval(text_in_expr + text_in_box)
    entr_label.configure(text = str(result))
  except:
    entr_label.configure(text = 'ERROR !!!')
        

expression = tk.Label(window, text = '', bg = 'grey', width = 36, height= 3, borderwidth = 3, relief = 'ridge', anchor = tk.E)
expression.grid(column = 0, row = 0, columnspan = 5)

entr_label = tk.Label(window, text = '', bg = 'grey', font = ('Arial bold', 15), width = 22, height= 3, borderwidth = 3, relief = 'ridge', anchor = tk.E)
entr_label.grid(column = 0, row = 1, columnspan = 5)

brow = 2
bcol = 0
num_list = [[7,8,9,],[4,5,6,],[1,2,3,],['X', 'X','.']]
for kk in range (len(num_list)):
  for jj in range(len(num_list[0])):
      if num_list[kk][jj] != 'X':
        tk.Button(text = num_list[kk][jj], command = lambda x = kk, y = jj: press_num(num_list[x][y])).grid(row = kk+brow, column = jj+bcol, sticky= tk.NSEW)



tk.Button(text = ' / ', fg = 'black', bg = 'grey', command= lambda: press_op('/')).grid(row=2, column = 3, sticky= tk.NSEW)
tk.Button(text = ' C ', fg = 'black', bg = 'grey', command = press_C).grid(row=2, column = 4, rowspan= 2, sticky= tk.NSEW)

tk.Button(text = ' * ', fg = 'black', bg = 'grey', command= lambda: press_op('*')).grid(row=3, column = 3, sticky= tk.NSEW)

tk.Button(text = ' - ', fg = 'black', bg = 'grey', command= lambda: press_op('-')).grid(row=4, column = 3, sticky= tk.NSEW)
tk.Button(text = ' = ', fg = 'black', bg = 'grey', command= press_eq).grid(row=4, column = 4, rowspan= 2, sticky= tk.NSEW)


tk.Button(text = ' 0 ', fg = 'black', bg = 'grey', command= lambda: press_num(0)).grid(row=5, column = 0, columnspan = 2, sticky= tk.NSEW)
tk.Button(text = ' + ', fg = 'black', bg = 'grey', command= lambda: press_op('+')).grid(row=5, column = 3, sticky= tk.NSEW)


tk.mainloop()