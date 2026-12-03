# Video toolkit setup (Linux cloud container)

Run these at the start of a fresh session:

```bash
pip install -U yt-dlp                 # Ubuntu's apt build is outdated and unreliable
npm i -g hyperframes@0.10.10
git clone --depth 1 https://github.com/ggml-org/whisper.cpp ~/tools/whisper.cpp
cmake -S ~/tools/whisper.cpp -B ~/tools/whisper.cpp/build -DCMAKE_BUILD_TYPE=Release
cmake --build ~/tools/whisper.cpp/build -j4
bash ~/tools/whisper.cpp/models/download-ggml-model.sh small.en   # needs huggingface.co allowed
(cd templates/remotion && npm install)
```

FFmpeg 6.1.1 (with libx264, libx265, aac and drawtext) is already installed.

Remotion: `templates/remotion/remotion.config.ts` points Remotion at the
pre-installed headless Chrome, because its own download host (remotion.media) is blocked.
Render with: `cd templates/remotion && npx remotion render src/index.ts Hello out.mp4`

HyperFrames: `cd templates/hyperframes && hyperframes render -o out.mp4`
