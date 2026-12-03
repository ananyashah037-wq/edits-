Episode 2 edit (HyperFrames).
Add the raw clip as raw.mp4 and then run: hyperframes render -o ep2.mp4

Final export: hyperframes render --resolution portrait-4k --quality delivery --video-frame-format png -o ep2-4k.mp4
Then: ffmpeg -i ep2-4k.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k -movflags +faststart Episode2-4K.mp4
