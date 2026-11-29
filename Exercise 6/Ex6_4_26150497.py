'''A music application stores song titles and durations in two lists:
songs = ["Shape of You", "Believer", "Perfect", "Memories"]
duration = [4.2, 3.4, 4.4, 3.1]
a) Combine the lists into a dictionary using zip().
b) Display each song and its duration.
c) Find the longest song.
d) Display songs shorter than four minutes.
e) Calculate the total playlist duration.'''

total=0
songs = ["Shape of You", "Believer", "Perfect", "Memories"]
duration = [4.2, 3.4, 4.4, 3.1]
playlist = dict(zip(songs, duration))
print("Playlist Dictionary:", playlist)
for i,j in playlist.items():
    print(i, ":",j, "minutes")

long = duration[0]
index = 0
for i in range(len(duration)):
    if duration[i] > long:
        long = duration[i]
        index = i
print("Longest Song:", songs[index])
print("Duration:", long, "minutes")
print("Songs Shorter Than 4 Minutes:")
for song, time in playlist.items():
    if time < 4:
        print(song, ":", time, "minutes")
    total=total+time
print("Total Playlist Duration:", total, "minutes")
