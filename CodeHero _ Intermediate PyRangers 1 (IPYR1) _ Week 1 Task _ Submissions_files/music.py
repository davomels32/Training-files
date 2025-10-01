import tkinter as tk
import os
import pygame

class MusicPlayer:
    def __init__(self, master):
        self.master = master
        master.title("Music Player")

        self.playlist = []
        self.current_index = 0

        self.play_button = tk.Button(master, text="Play", command=self.play)
        self.pause_button = tk.Button(master, text="Pause", command=self.pause)
        self.stop_button = tk.Button(master, text="Stop", command=self.stop)
        self.next_button = tk.Button(master, text="Next", command=self.next_track)
        self.previous_button = tk.Button(master, text="Previous", command=self.previous_track)

        self.play_button.grid(row=0, column=0)
        self.pause_button.grid(row=0, column=1)
        self.stop_button.grid(row=0, column=2)
        self.previous_button.grid(row=0, column=3)
        self.next_button.grid(row=0, column=4)

        self.load_playlist()

    def load_playlist(self):
        # Change this directory to the path of your music library
        music_dir = "/path/to/your/music/library"
        self.playlist = [os.path.join(music_dir, file) for file in os.listdir(music_dir) if file.endswith(".mp3")]

    def play(self):
        pygame.mixer.init()
        pygame.mixer.music.load(self.playlist[self.current_index])
        pygame.mixer.music.play()

    def pause(self):
        pygame.mixer.music.pause()

    def stop(self):
        pygame.mixer.music.stop()

    def next_track(self):
        self.current_index = (self.current_index + 1) % len(self.playlist)
        self.play()

    def previous_track(self):
        self.current_index = (self.current_index - 1) % len(self.playlist)
        self.play()

root = tk.Tk()
app = MusicPlayer(root)
root.mainloop()
