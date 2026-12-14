GOAL:    Veyora product demo cut to the provided ElevenLabs voiceover (English, Indian voice) using the silent 1080p screen recording.
OUTPUT:  HyperFrames, 1920x1080, 30 fps, 100.0 s. Render: ../output/veyora-demo-v3.mp4
SOURCE:  assets/recordings/demo.mp4 (Veyora_Demo_Silent_1080p.mp4), assets/voiceovers/vo.mp3 -> vo_norm.wav (-16 LUFS target),
         word timings in assets/voiceovers/vo.transcript.json (faster-whisper medium.en).
EDIT:    Do not hand-edit compositions/*.html or index.html: change the tables in build/build.py and run `python build/build.py`.
LOOK:    Brand plum radial #432b38 -> #2b1b24 for hook/end card; light dotted ground #f7f6fa for the product;
         real UI in a 1600x900 window (18px radius); amber #e08a1e rationed to one word per title, stat-card bar, URL pill; Inter 800/600 + JetBrains Mono.
SHOTS:
  00.0-11.4  Hook (plum). Real fleet data chips (plates, drivers, invoices) juggle on screen; nouns land on their spoken words
             (Trucks/Drivers/Fuel slips/Unpaid bills, then Calls/Chats/Spreadsheets); chips are pulled into the Veyora mark, "All of it. One place."
  11.4-95.2  Demo (light). The logo square opens into the app window. 12 chapters, each a retimed slice of the recording
             (data-media-start + playback-rate), chapter title left, a short phrase right synced to the VO, punch-ins to the control named,
             a settle on each cut, stat cards (fleet total, outstanding, expense checks) in empty screen space.
  95.2-100   End card (plum). Window closes back into the mark; wordmark wipes in; "Run your fleet, not your spreadsheets." word-synced; veyora-ai.me pill.
SOUND:   VO 1.0, bgm.mp3 (from earlier project) 0.13 with fades, ticks/pops on hook words, impact on the mark, soft clicks on chapter cuts, chime on URL.
OPEN:    VO says "Transit Ops" (8.84 s, 95.22 s) while the UI and logo say "Veyora".
BANNED:  invented screens or numbers; slow UI zoom creeps; logo docked in a corner; text over app controls; 3D tilts; glow/particles.
