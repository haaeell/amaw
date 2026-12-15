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
  help: 'Cari lima hati di sepanjang jalan. Lewati batang kayu: lompat (Spasi / tombol ⤴ di HP) atau jalan di sampingnya; E / tombol ♡ untuk membaca hati. Geser layar untuk memutar kamera.',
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
  memories: [
    {title:'01 — Your Smile',icon:'🌸',photo:'',text:'Aku suka lihat kamu senyum, apalagi kalau aku yang bikin kamu senyum. Semoga kamu selalu punya banyak alasan untuk bahagia ya, cantik.'},
    {title:'02 — Our Little Moments',icon:'💗',photo:'',text:'Aku selalu senang menghabiskan waktu sama kamu. Entah itu makan bareng, jalan-jalan, ngobrol, atau sekadar duduk berdua. Hal-hal sederhana seperti itu yang sering bikin aku kangen.'},
    {title:'03 — Always Here for You',icon:'🧸',photo:'',text:'Kalau suatu hari kamu merasa capek atau ada banyak hal yang kamu pikirkan, jangan lupa cerita sama aku ya, sayang. Kamu nggak harus selalu kuat. Boleh istirahat, boleh manja, dan boleh minta ditemenin.'},
    {title:'04 — Proud of You',icon:'✨',photo:'',text:'Aku tahu ada banyak hal yang ingin kamu capai. Semoga semua usaha dan kerja keras kamu mendapatkan hasil yang baik. Aku ingin melihat kamu berhasil, bahagia, dan bangga sama diri sendiri. Semangat terus ya, bebe. Aku selalu doakan yang terbaik buat kamu.'},
    {title:'05 — Our Future',icon:'💌',photo:'',text:'Aku masih punya banyak hal yang ingin aku lakukan sama kamu. Mengunjungi tempat baru, mencoba makanan baru, merayakan hari-hari spesial, atau sekadar menghabiskan waktu bersama tanpa harus memikirkan kapan waktunya pulang. Semoga suatu hari nanti semua itu bisa kita lakukan lebih sering. Happy birthday, sayang. I love you.'}
  ]
};