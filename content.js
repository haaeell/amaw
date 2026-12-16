// Ubah tulisan, foto, dan musik di sini. Foto tiap hati: isi photo dengan nama file, misalnya 'foto-1.jpg'.
// Musik permainan dan kado ada di folder yang sama dengan file ini.
window.CONTENT = {
  player: 'Amaw',
  from: 'Hael',
  age: 25,
  candleConversation: [
    'Hael: Happy birthday, sayang. Semoga semua yang kamu harapkan bisa tercapai.',
    'Amaw: Aamiin. Terima kasih, sayang!'
  ],
  musicGame: 'main.mp3',
  musicGift: 'kado.mp3',
  // Teks layar pembuka (amplop & surat). Edit di sini saja.
  openingTitle: 'Amaw’s Little Universe',
  openingSubtext: 'Of all the universes, I’m glad we exist in the same one.',
  openingEyebrow: 'A little world, made with love',
  letterGreeting: 'Hai, Amaw,',
  letterLines: [
    'Aku mungkin belum bisa memberikan seluruh dunia untukmu.',
    'Jadi, aku membuatkan satu dunia kecil yang hanya menjadi milik kita berdua.',
    'Mau menjelajahinya bersamaku?'
  ],
  letterSignoff: '— Hael ♡',
  enterLabel: 'Enter Our Universe ✧',
  continueLabel: 'Continue Our Journey',
  tapHint: 'Tap the letter to open ♡',
  ending: 'Happy birthday, sayang. Semoga di umur 25 ini kamu lebih banyak bahagianya, lebih sedikit sedihnya, selalu sehat, dan dimudahkan dalam segala hal yang sedang kamu perjuangkan. Semoga makin sayang juga sama aku, hehe.',
  letter: 'Terima kasih ya, sayang, sudah hadir dan menjadi bagian dari hidup aku. Aku senang bisa berbagi banyak hal sama kamu, dari cerita sederhana sampai rencana masa depan. Aku mungkin masih punya banyak kekurangan, tapi aku ingin terus belajar menjadi pasangan yang lebih baik buat kamu. Semoga kita bisa merayakan banyak ulang tahun bersama. I love you, bebe.',
  questStart: 'Masih ada {remaining} hati yang harus kamu temukan. Semangat ya, cantik!',
  questFinish: 'Yeay, semuanya sudah ditemukan! Sekarang lanjut ke jembatan pink ya, sayang. Ada kejutan kecil yang menunggu kamu.',
  haelGreeting: 'Hai, sayang. Akhirnya sampai juga. Aku udah menyiapkan beberapa hal buat kamu. Semoga kamu suka ya.',
  haelQuestions: [
    {question:'Kenapa ada lima hati?',answer:'Karena aku punya beberapa hal yang ingin aku sampaikan ke kamu. Sekalian biar kamu nggak terlalu cepat sampai ke hadiah, hehe.'},
    {question:'Kelinci ini siapa?',answer:'Teman perjalanan kamu, bebe. Aku sengaja ajak dia biar kamu nggak jalan sendirian. Lucu kan?'},
    {question:'Apa harapanmu untuk kita?',answer:'Aku berharap kita selalu punya alasan untuk saling memilih, saling memahami, dan terus memperbaiki diri. Semoga suatu hari nanti kita nggak perlu berjauhan lagi.'}
  ],
  welcome: 'Welcome, {player}! Enjoy your little adventure, sayang.',
  help: 'Gerak: joystick, WASD, atau tombol panah di keyboard. Lari: tarik joystick sampai penuh, tahan tombol Lari, atau Shift. Lompat: tombol ⤴ / Spasi. Interaksi: tombol ♡ / E / tap objeknya langsung. Kamera: geser layar untuk memutar, cubit untuk zoom, tombol ⊙ untuk kembali ke tengah. Tap tanah untuk berjalan ke sana. Buka 🧭 Our Little Adventure untuk semua aktivitas & panduan. Lewati batang kayu dengan melompat atau jalan di sampingnya.',
  fountainMessages: [
    'Istirahat sebentar ya, bebe. Nggak perlu buru-buru.',
    'Bagus ya tempatnya? Kapan-kapan kita cari tempat seperti ini buat jalan-jalan berdua.',
    'Coba senyum dulu, cantik. Nah, gitu dong hehe.'
  ],
  // Dialog spontan Hael sebagai companion. Tambah/edit baris di sini saja.
  companionDialogues: {
    idle: [
      'Kok diem aja? Sini aku temenin.',
      'Lagi mikirin apa, sayang?'
    ],
    walking: [
      'Mau ke mana? Aku ikut.',
      'Jalannya pelan-pelan, aku mau lama-lama sama kamu.'
    ],
    close: [
      'Kok cantik banget sih hari ini?',
      'Sebentar, belum peluk hari ini.'
    ],
    talk: [
      'Aku di sini, sayang.',
      'Hari ini kamu hebat banget.',
      'Aku sayang kamu, tau.'
    ]
  },
  // Mini game Catch My Love. Edit dialognya di sini saja.
  catchIntroLine: 'Katanya kamu sayang banget sama aku. Coba tangkap semua hati dari aku, bisa nggak?',
  catchEncouragements: [
    'Ayo sayang, tangkap cintaku!',
    'Eh, yang itu jangan sampai lepas!',
    'Pinter banget pacar aku.',
    'Banyak banget ya cinta aku buat kamu.',
    'Semangat, sayang!'
  ],
  catchEndingLine: 'Kamu mungkin cuma bisa menangkap beberapa hati tadi. Tapi rasa sayang aku ke kamu nggak bisa dihitung, karena nggak ada habisnya.',
  catchEggLine: "You don't need to catch my heart, Amaw. It's already yours.",
  headPatLines: [
    'Pinter banget sayang aku.',
    'Capek ya? Sini aku elus kepalanya.',
    'You did well today, sayang.'
  ],
  kissLines: [
    'Muah, sayangku.'
  ],
  bunnyMessages: [
    'Sepertinya dia nyaman sama kamu.',
    'Dia minta dielus lagi tuh, sayang.',
    'Lucu banget ya? Tapi masih lucuan kamu sedikit, hehe.'
  ],
  // Objective, tutorial Hael, dan bantuan cerdas. Edit teksnya di sini saja.
  objectives: {
    meetHael: {title:'Sapa Hael ♡', desc:'Dekati Hael lalu sapa dia.'},
    hearts: {title:'Temukan 5 hati ♡', desc:'Ikuti jalan setapak dan temukan hati-hati yang bercahaya.'},
    birthday: {title:'Kejutan Ulang Tahun ♡', desc:'Semua hati sudah terkumpul! Pergi ke jembatan pink, ada kejutan kecil menunggumu.'},
    garden: {title:'Memory Garden 🌸', desc:'Lewati gerbang di ujung jembatan menuju taman kenangan kita.'},
    memories: {title:'Discover Our Memories', desc:'Sentuh bunga-bunga kenangan sampai semuanya mekar.'},
    secret: {title:'Bunga Emas Rahasia ✧', desc:'Ada satu bunga istimewa yang menunggu di taman.'},
    catchLove: {title:'Catch My Love 💖', desc:'Sapa Hael lalu pilih Catch My Love dari menunya.'},
    enjoy: {title:'Enjoy Our Little Universe', desc:'Semua sudah kamu jelajahi. Bersantai saja di taman kita ♡'}
  },
  tutorialTitles: ['Ayo jalan dulu 🚶‍♀️','Jalan ke Hael ♡','Sapa Hael dengan Interaksi','Ikuti penunjuk tujuan','Buka Our Little Adventure'],
  tutorialLines: [
    'Hai sayang! Geser joystick ini buat jalan ya. Di komputer pakai WASD. Coba jalan sebentar.',
    'Nah! Sekarang jalan ke arah aku ya, sayang.',
    'Sudah sampai! Kalau mau ngobrol atau main sama aku, tekan tombol Interaksi — atau tap aku langsung.',
    'Lihat hati bercahaya itu? Ikuti pin dan panah penunjuknya ya, sayang. Dekati sampai dekat.',
    'Terakhir, tombol kompas ini membuka Our Little Adventure. Di sana ada semua aktivitas kita.',
    'Kamu sudah bisa semuanya, sayang! Kalau bingung, tekan tombol kompas — atau panggil aku lewat Guide Me ♡'
  ],
  assistLines: {
    hearts: ['Bingung mau ke mana? Ikuti pin hati itu ya, sayang.','Hati berikutnya bercahaya di sepanjang jalan. Pelan-pelan saja, aku temenin.'],
    finale: ['Coba deketin jembatan pink itu, sayang. Ada kejutan kecil di sana.'],
    meetHael: ['Aku di sini, sayang. Jalan ke arah aku ya.'],
    garden: ['Mau lihat taman kenangan kita? Lewat gerbang di ujung jembatan ya.'],
    memories: ['Bunga kenangan kita masih ada yang belum mekar. Dekati yang bercahaya ya.'],
    secret: ['Ada satu bunga emas istimewa di taman. Dekati ya, sayang.'],
    catchLove: ['Ada permainan seru nih, mau coba? Sapa aku lalu pilih Catch My Love.'],
    enjoy: ['Santai saja ya, sayang. Taman ini selalu terbuka buat kita berdua.']
  },
  assistDirection: 'Tujuannya di {dir} sana, sayang. Ayo, aku temenin ♡',
  guideLead: 'Ayo, ikut aku ya, sayang ♡',
  guideWait: 'Aku tunggu di sini ya ♡',
  guideArrived: 'Sampai! Ini tempatnya, sayang ♡',
  memories: [
    {title:'01 — Your Smile',icon:'🌸',photo:'assets/memories/hati-1.jpg',text:'Aku suka lihat kamu senyum, apalagi kalau aku yang bikin kamu senyum. Semoga kamu selalu punya banyak alasan untuk bahagia ya, cantik.'},
    {title:'02 — Our Little Moments',icon:'💗',photo:'assets/memories/hati-2.jpg',text:'Aku selalu senang menghabiskan waktu sama kamu. Entah itu makan bareng, jalan-jalan, ngobrol, atau sekadar duduk berdua. Hal-hal sederhana seperti itu yang sering bikin aku kangen.'},
    {title:'03 — Always Here for You',icon:'🧸',photo:'assets/memories/hati-3.jpg',text:'Kalau suatu hari kamu merasa capek atau ada banyak hal yang kamu pikirkan, jangan lupa cerita sama aku ya, sayang. Kamu nggak harus selalu kuat. Boleh istirahat, boleh manja, dan boleh minta ditemenin.'},
    {title:'04 — Proud of You',icon:'✨',photo:'assets/memories/hati-4.jpg',text:'Aku tahu ada banyak hal yang ingin kamu capai. Semoga semua usaha dan kerja keras kamu mendapatkan hasil yang baik. Aku ingin melihat kamu berhasil, bahagia, dan bangga sama diri sendiri. Semangat terus ya, bebe. Aku selalu doakan yang terbaik buat kamu.'},
    {title:'05 — Our Future',icon:'💌',photo:'assets/memories/hati-5.jpg',text:'Aku masih punya banyak hal yang ingin aku lakukan sama kamu. Mengunjungi tempat baru, mencoba makanan baru, merayakan hari-hari spesial, atau sekadar menghabiskan waktu bersama tanpa harus memikirkan kapan waktunya pulang. Semoga suatu hari nanti semua itu bisa kita lakukan lebih sering. Happy birthday, sayang. I love you.'}
  ]
};