# Extra content: longer FAQ for every device and the full FLOW page.
COMMON_INSTALL = ("How do I install it?", "Unzip the download, open the folder in your language and copy the device to the folder written in the README. Install the two fonts from the Fonts folder so the interface looks right. Then find the device in Live's browser under User Library.")
COMMON_PWYW = ("Why pay what you want?", "Pay what feels fair to you, from $3. Every payment goes into new AEQUUS devices, updates and the plugins we are working on.")
COMMON_UPD = ("Will I get updates?", "Yes, for free. When a new version is out, a small UPDATE badge appears at the bottom of the device (it only reads our version list, nothing about you is sent). Download it with the link from your order email.")
COMMON_UPD_Q = ("Will I get updates?", "Yes, for free. New versions go to the same download link from your order email. Follow @aequuscrew to hear about them first.")
COMMON_MAIL = ("Something is not working. Who do I write to?", "Email aequuscollective@gmail.com with your Live version, your system and what happened. A short screen video helps a lot. We answer every message.")
COMMON_STD = ("Does it work in Live Standard or Intro?", "It needs Max for Live. Live Suite has it built in; Live Standard needs the Max for Live add-on. Live Intro and Lite can't run Max for Live devices.")
COMMON_LANG = ("Why are there English and Russian versions?", "The device is the same; only the interface text and hints are translated. Install the one you like, or both.")
COMMON_USE = ("Can I use it in tracks I release?", "Yes. Everything you make with AEQUUS devices is yours, with no royalties and no credit needed. A tag @aequuscrew is always appreciated.")
COMMON_SHARE = ("Can I share the device with friends?", "Please send them the link to this page instead of the file. Free or pay what you want, the link keeps everyone on the latest version.")

FAQ = {
 "quantize-live": [
  ("Does it add latency?", "No. Early notes wait for the grid, late notes play immediately. Nothing is delayed beyond the grid."),
  ("Why does my recorded clip have the original timing?", "Live records MIDI before MIDI effects. Record on a second track with MIDI From set to the Quantize Live track and Post FX, or clean the clip afterwards with AEQUUS Quantize."),
  ("What does CATCH do?", "CATCH decides which notes get moved at all. Notes close to the grid are pulled in; notes far from it are treated as intentional and stay exactly where you played them."),
  ("What is WINDOW?", "How early a note may come and still wait for the grid, in milliseconds. A bigger window catches sloppier playing but feels a little heavier."),
  ("Can I use it on drums from a pad controller?", "Yes, that is what Drums mode is made for. It snaps tight and keeps flams and ghost notes that are clearly on purpose."),
  ("Does it change velocity?", "No. Only timing. Your dynamics stay as you played them."),
  ("Does it work on Mac?", "It is built for Live 12 on both systems. It was made and tested on Windows; macOS has been tested less, so tell us if anything looks wrong."),
  COMMON_STD, COMMON_INSTALL, COMMON_UPD_Q, COMMON_USE, COMMON_MAIL],
 "quantize": [
  ("I can't see it in the Transform panel.", "It must be in User Library / MIDI Tools / Max Transformations, not in Presets. Restart Live after copying."),
  ("Does it work in Live 11?", "No. MIDI Tools exist only in Live 12."),
  ("Can I undo it?", "Yes, it is a normal clip edit: Ctrl+Z / Cmd+Z."),
  ("How is it different from Live's own quantize?", "Live's quantize moves every note by the same amount. AEQUUS Quantize moves only the notes that need it (CATCH), keeps chords together, adds swing and lets you choose what happens to note lengths."),
  ("What do the length modes do?", "Keep leaves lengths alone, Snap ends moves note ends to the grid, Legato stretches each note to the next one, Mono does the same but never lets notes overlap. Mono is great for basslines."),
  ("Do I need Quantize Live too?", "No, they work on their own. Quantize Live fixes timing while you play, Quantize cleans up clips you already recorded. Together they cover the whole session."),
  ("Does it work on Mac?", "It is built for Live 12 on both systems. It was made and tested on Windows; macOS has been tested less, so tell us if anything looks wrong."),
  COMMON_STD, COMMON_INSTALL, COMMON_UPD_Q, COMMON_USE, COMMON_MAIL],
 "chords": [
  ("The chords are not in my key.", "Set the Scale in Live and keep LOCK on."),
  ("How do I get the chords into a clip?", "Start the song, play your chords, then press PRINT. A MIDI clip with the full chords appears on the same track in the Arrangement, in the same bars. THRU then turns on, so the clip plays as written and AEQUUS Bass still follows it."),
  ("What does THRU do?", "With THRU on, Chords lets notes pass exactly as they are, so a printed clip is not turned into chords a second time. It still tells AEQUUS Bass which chord is playing. Turn THRU off to play live again."),
  ("Which scales does it support?", "Every scale in Live's Scale menu. Chords reads the scale from Live, so changing it in Live changes the chords at once."),
  ("What do the moods change?", "Which chord colours are used, how the chord is voiced and which next chords are suggested. Dark leans on minor and tense colours, Dreamy on open 9ths and sus, Club on short punchy shapes."),
  ("What are the blue numbers on the keyboard?", "Good next chords from where you are now. 1 is the strongest move. Turn FRESH up for more surprising suggestions."),
  ("Can I play melodies with it?", "Yes. Switch to NOTES: you play one note at a time and the hints follow the chords another AEQUUS Chords is playing."),
  ("Which synths does it work with?", "Any instrument on the track: Live's devices, VST and AU plugins, samplers. Chords only sends MIDI notes."),
  ("Can I use two Chords devices at once?", "Yes. A common setup is one in CHORDS mode for the pad and one in NOTES mode for a lead over it."),
  ("How does it work with AEQUUS Bass?", "Every chord you play is sent to AEQUUS Bass on any track automatically. No routing, no setup."),
  COMMON_PWYW, COMMON_STD, COMMON_INSTALL, COMMON_UPD, COMMON_USE, COMMON_MAIL],
 "bass": [
  ("AUTO plays nothing.", "Press play in Live and make sure the device is in AUTO, not THRU."),
  ("Does it need AEQUUS Chords?", "No. Without Chords it uses the song's scale. With Chords it follows every chord change automatically."),
  ("What is the difference between ROLL and ROLL B?", "ROLL writes a whole new line. ROLL B keeps the main line (A) and only writes a new answer for the B and C bars. Press them as many times as you want."),
  ("What do the phrase forms mean?", "Each letter is one bar of the 4-bar phrase. A is the main line, B answers it with a new second half, C changes more. AAAB repeats three times and answers at the end."),
  ("Will PRINT overwrite my clip?", "PRINT creates a new clip in the bars you played. After printing the device switches to THRU, so the clip plays alone and nothing doubles."),
  ("Does it play my existing bassline?", "In THRU mode your own notes pass through untouched. The device only adds notes in PLAY, AUTO and GEN."),
  ("Which bass sound should I use?", "Any mono bass: Operator, Analog, Wavetable, Serum, a sub sample. Use mono or legato on the synth for slides."),
  ("Can I play it from a keyboard?", "Yes. In PLAY mode the white keys C to B are roles of the chord, so one hand plays a correct bassline over any progression."),
  COMMON_PWYW, COMMON_STD, COMMON_INSTALL, COMMON_UPD, COMMON_USE, COMMON_MAIL],
}

FLOW = dict(slug="flow", name="FLOW", word="FLOW", kind="Instrument", price="dev",
  card="flow.jpg", cover="flow-seq.jpg",
  tagline="A groove box that thinks in feelings.",
  desc="A whole groove in one big window: eleven sounds of its own, a deep sequencer, moods instead of genres, its own effects and master, and export of every part to its own track in Live, as MIDI or with its sound.",
  short="A groove box with its own sounds and export to tracks.",
  facts=[("TYPE", "Instrument"), ("STATUS", "In development"), ("SOUNDS", "11 parts + HISS"), ("LIVE", "12.3 or newer")],
  features=[
    ("flow-seq.jpg", "Six moods, one ROLL", "SEQ page: 11 parts, patterns A–D, the living grid and THREE MINDS",
     "Pick a feeling: DEEP, HYPNOTIC, GROOVY, TRIBAL, SOULFUL or EMOTIVE. Each mood was tuned by ear against real club records: the kick, the swing, the bass, the chord colours. Press ROLL and FLOW writes a full groove in that mood, in the key and tempo of your song.",
     ["Kick, clap/rim, hat, open hat, shaker, perc, bass, chord, pluck, tom low, tom high",
      "Tempo and key always follow Live",
      "The accent colour changes with the mood, everything that plays lights up"]),
    ("flow-grid.jpg", "A sequencer that goes deep", "Draw, select, move and ratchet notes like in a piano roll",
     "Four patterns A–D per groove with COPY, PASTE and CLEAR. Draw or box-select notes, move them on or off the grid with Alt, delete, and undo up to 40 steps. Grid 1/8, 1/16 or 1/32.",
     ["Per part: SWING, NUDGE ±40 ms, LEN 1–64 steps for polyrhythms, FWD / REV / PING-PONG, its own dice, MUTE",
      "Per note: velocity, CHANCE and RATCHET 1–4×",
      "PERC plays one tone or TALK mode, always in key; toms tuned to the root and fifth"]),
    ("flow-hiss.jpg", "HISS: the air between the hits", "The HISS row under the sequencer",
     "A texture layer that sits under the groove the way it does on records. Choose the colour AIR, DUST or DARK, the motion STEADY, BREATH, PUMP or CRACKLE, then the level, its key and how much room it gets. Off by default.", []),
    ("flow-dancers.jpg", "THREE MINDS", "AE, QU and US dance to the groove",
     "Three neon dancers live in the window: AE moves with the kick, QU with the bass, US with the top. Each mood has its own dance, they hit a pose every four bars and turn around on ROLL. Click one and it says hi and lights up its parts.", []),
    ("flow-sound.jpg", "SOUND: shape every part", "SOUND page with a knob set for each part",
     "Every part has its own knobs on top of the mood's sound, where zero is the approved sound and double-click brings it back. Names you know from Ableton and Serum: TUNE, DECAY, PUNCH, CUTOFF, RESONANCE, DRIVE.",
     ["Full ADSR on BASS, CHORD and PLUCK, with a live envelope graph",
      "LANE MIX: level, reverb and delay send per part",
      "SOLO, DIE (random sound) and INIT"]),
    ("flow-samples.jpg", "SAMPLES: bring your own sounds", "SAMPLES page: your own sample on any drum part",
     "Drag any sample from Live's browser onto FLOW to put it on a drum part. Play only FLOW's synth, only your sample, or LAYER both.",
     ["START, LENGTH, TUNE and GAIN per sample", "Your chance, ratchets, swing and MIDI pads all play the sample too",
      "Samples are saved with your Live Set"]),
    ("flow-chords.jpg", "CHORDS: harmony that moves", "CHORDS page with EVOLVE and CHORDS IN",
     "FLOW leads the harmony by mood on its own. Turn on EVOLVE and the chord moves every 4 to 32 bars along a path, so a loop turns into a progression. Choose who follows: bass, chord, pluck. Drums never change.",
     ["CHORDS IN: play AEQUUS Chords on another track and FLOW builds the groove around your chords",
      "Paths: MOOD, i → VI, i → iv, i → VI → iv → VII"]),
    ("flow-space.jpg", "SPACE and MASTER", "SPACE page: reverb, delay, master and meters",
     "A small set of effects, each made to sound good. Reverb in MOOD, ROOM, HALL, PLATE or DARK, delay in PING-PONG, STEREO, TAPE or DUB, both at zero until you want them. PUMP breathes the groove with the kick.",
     ["MASTER: GLUE, TILT, WARMTH and WIDTH, then a clean limiter that never clips",
      "Meters: loudness, peak, RMS, stereo width and a 4-band balance"]),
    ("flow-export.jpg", "EXPORT to Live", "EXPORT page: every part to its own track",
     "When the groove is ready, FLOW puts it into your song. Choose the patterns, how many times to repeat them and which sounds, then Session or Arrangement. Swing, nudge, ratchets and chance come with it.",
     ["MIDI ONLY: clean MIDI to play with your own sounds",
      "MIDI + FLOW SOUND: FLOW records each sound and puts it in a Simpler next to the clip",
      "FLOW then mutes the exported parts so nothing plays twice; TURN FLOW BACK ON brings them back"]),
    ("flow-sound-crop.jpg", "Hands on: MIDI in, Push and controllers", "Play FLOW from pads and keys",
     "FLOW listens to MIDI. Pads C1 to D#2 play the drums in Drum Rack layout, the other notes play BASS, CHORD or PLUCK as a keys voice with its own octave. 104 knobs are Live parameters in 12 named banks, so Push, Launchkey and Launchpad pick them up, and you can automate any of them.", []),
  ],
  roadmap=[("GROOVE STEAL", "Drop any track or loop and FLOW takes its groove: timing, accents and swing, then puts it on your pattern."),
           ("TAP TO TEACH", "Tap a rhythm and FLOW learns your hand."),
           ("Presets", "Sound presets for different styles, made by AEQUUS."),
           ("AEQUUS DUCK", "A small companion device that ducks any track in time with FLOW's kick.")],
  steps=[("Load FLOW", "Drop FLOW on an empty MIDI track and press OPEN for the big window."),
         ("Pick a mood and ROLL", "Choose the feeling and roll until the groove grabs you."),
         ("Make it yours", "Edit notes in SEQ, shape the sounds in SOUND, add your samples."),
         ("Export", "Send every part to its own track and keep building the song.")],
  details=[("Format", "Max for Live instrument (.amxd) with its own window"), ("Requires", "Ableton Live 12.3+, Suite or Standard with Max for Live"),
           ("Sounds", "Its own synthesis, no sample library needed; your samples on 8 drum parts"),
           ("Controllers", "Push, Launchkey, Launchpad, any MIDI pads and keys"), ("Status", "In development, release date to be announced")],
  faq=[("When is FLOW coming out?", "It is in development and already runs in Live. We will announce the release on Instagram @aequuscrew and on this page."),
       ("Do I need samples?", "No. Every sound is FLOW's own synthesis. You can add your own samples to the drum parts if you want."),
       ("Is it only for one genre?", "No. FLOW thinks in feelings, not genres: DEEP, HYPNOTIC, GROOVY, TRIBAL, SOULFUL, EMOTIVE. They fit deep, melodic and hypnotic club music best."),
       ("Can I take the groove out of FLOW into my track?", "Yes. EXPORT puts every part on its own track in Session or Arrangement, as MIDI only or as MIDI with FLOW's sound in a Simpler."),
       ("Does it follow my song's key and tempo?", "Always. Tempo comes from Live and the key from Live's Scale. With AEQUUS Chords and CHORDS IN, it follows the chords you play."),
       ("Can I automate it?", "Yes. 104 controls are Live parameters, grouped in 12 banks for Push and other controllers."),
       ("Is it heavy on the CPU?", "FLOW is one instrument for the whole groove, so it is lighter than eleven separate synths with effects. We keep the effect set small on purpose."),
       ("Will it work with Quantize, Chords and Bass?", "Yes. All AEQUUS devices are made to work together; FLOW listens to AEQUUS Chords directly."),
       ("How much will it cost?", "The price will be announced at release. Follow @aequuscrew to hear first."),
       ("Will there be a VST version?", "AEQUUS Devices is planning plugins and more formats. Max for Live comes first."),
       COMMON_MAIL],
  related=["chords", "bass"])

# ---------- What's new: newest first. Add a line here with every release ----------
CHANGELOG = [
 ("2026-12-27", "chords", "AEQUUS Chords", "1.0", "First release.", [
   "One key plays a whole chord in your scale, picked by mood: Dark, Melancholic, Dreamy, Euphoric, Club, Hypnotic",
   "Next-chord hints right on the keyboard, NOTES mode for melodies",
   "PRINT: what you played becomes a MIDI clip in the Arrangement; THRU plays printed clips as written",
   "Sends every chord to AEQUUS Bass, no routing",
   "Shows an UPDATE badge when a new version is out"]),
 ("2026-12-27", "bass", "AEQUUS Bass", "1.1", "First release.", [
   "PLAY: white keys are roles of the current chord, AUTO: the bass grooves by itself",
   "GEN: a new 4-bar phrase with every ROLL, grooves Offbeat, Rolling, Synco, Long, Octave, Walk, forms AAAB, AABA, ABAB, AABC",
   "ROLL B writes a new answer and keeps the main line",
   "PRINT to a clip, follows AEQUUS Chords or your song's scale",
   "Shows an UPDATE badge when a new version is out"]),
 ("2026-12-22", "quantize-live", "AEQUUS Quantize Live", "1.0", "First release, free.", [
   "Real-time quantize with no added latency: early notes wait for the grid, late notes play at once",
   "Five modes: Drums, Pads, Chords, Bass, Melody"]),
 ("2026-12-22", "quantize", "AEQUUS Quantize", "1.0", "First release, free.", [
   "MIDI Tool for the clip's Transform panel: STRENGTH, CATCH, SWING, CHORD",
   "Length modes Keep, Snap ends, Legato, Mono"]),
]

# ---------- Reviews: ONLY real words from real people, with their permission ----------
# Each: ("quote", "name or @handle", "where it was said, e.g. Instagram / Reddit / email", "device slug or ''")
REVIEWS = []

# ---------- Newsletter form. Fill in after creating the account (see UPDATE.txt) ----------
# Buttondown: action = "https://buttondown.com/api/emails/embed-subscribe/<your username>"
NEWSLETTER_ACTION = "https://buttondown.com/api/emails/embed-subscribe/aequusdevices"
