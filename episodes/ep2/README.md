Episode 2 edit (HyperFrames).
Add the raw clip as raw.mp4 and then run: hyperframes render -o ep2.mp4

Final export: hyperframes render --resolution portrait-4k --quality delivery --video-frame-format png -o ep2-4k.mp4
Then: ffmpeg -i ep2-4k.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k -movflags +faststart Episode2-4K.mp4

## v4 (4K source)
- Source: `sdr4k.mp4`, the iPhone HLG 4K original tone-mapped to SDR (not committed). Rebuild it from the raw with:
  `ffmpeg -i raw4k.mp4 -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.1:saturation=1.12:gamma=0.75" -c:v libx264 -crf 12 -c:a copy sdr4k.mp4`
- Photo cutouts in `img/`; intro collage redesigned; slow zoom keyframes; bigger type.
