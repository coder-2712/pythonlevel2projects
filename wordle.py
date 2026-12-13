
import tkinter as tk
import random

guessnum = 0

def update_letters():
    for kk in range(26):
        if letters_done[kk] == True:
            letter_labels[kk].config(bg='white')
            letter_labels[kk].config(fg='green')

def getWord():

    global guessnum
    cnt = 0
    correct = 0

    guessedWord = EntryBox.get().lower()

    if guessedWord in wordlist and len(guessedWord) == 5:

        for kk in range(5):

            label = guess_labels[guessnum][kk]
            label.config(text=guessedWord[kk].upper())

            letters_done[letters.index(guessedWord[kk])] = True

            if guessedWord[kk] in chosen:

                if guessedWord[kk] == chosen[kk]:
                    label.config(bg='green', fg='white')
                    correct = correct + 1
        

                else:
                    label.config(bg='gold', fg='white')
                    print('kk = ', kk, ' yellow found ', 'cnt =', cnt)

                    if cnt < guessedWord.count(guessedWord[kk]) - chosen.count(guessedWord[kk]):
                        label.config(bg='grey', fg='white')
                        cnt = cnt + 1

            else:
                label.config(bg='grey', fg='white')

        update_letters()
        if correct == 5:
            GuessButton.config(state='disabled')
            resultlabel.config(text='You got it right!')

        else:
            guessnum = guessnum + 1

            if guessnum == 6:
                GuessButton.config(state='disabled')
                resultlabel.config(text='You lost')

        EntryBox.delete(0, tk.END)

    else:
        print('Invalid word, please enter again.')


window = tk.Tk()
window.title("Wordle")
window.geometry("300x320")

game_frame = tk.Frame(window)
game_frame.grid(row=0, column=0, sticky=tk.NSEW)

letter_frame = tk.Frame(window, borderwidth=1, relief='ridge')
letter_frame.grid(row=0, column=0, sticky=tk.NSEW, padx=180)


with open('Five_letterwords_new.txt') as file:
    words = file.read()

wordlist = words.split('\n')

chosen = random.choice(wordlist)
print(chosen)


guess_labels = []

for jj in range(6):
    row_labels = []

    for kk in range(5):
        labelguess = tk.Label(game_frame,
                              text='',
                              pady=5,
                              width=2,
                              font=12,
                              borderwidth=1,
                              relief='sunken')

        labelguess.grid(row=jj, column=kk, sticky=tk.NSEW, padx=2, pady=2)

        row_labels.append(labelguess)

    guess_labels.append(row_labels)


letters = 'abcdefghijklmnopqrstuvwxyz'

letter_labels = []
letters_done = [False]*26


for kk in range(26):

    r, c = divmod(kk, 3)

    labelletters = tk.Label(letter_frame,
                            text=letters[kk].upper(),
                            pady=5,
                            padx=5,
                            font=12,
                            width=2,
                            relief='sunken')

    labelletters.grid(row=r, column=c, sticky=tk.NSEW)
    letter_labels.append(labelletters)


EntryBox = tk.Entry(game_frame)
EntryBox.grid(row=99, column=0, columnspan=5)

GuessButton = tk.Button(game_frame, text="Guess", command=getWord)
GuessButton.grid(row=100, column=0, columnspan=5)

resultlabel = tk.Label(game_frame, text="")
resultlabel.grid(row=101, column=0, columnspan=5)


tk.mainloop()
