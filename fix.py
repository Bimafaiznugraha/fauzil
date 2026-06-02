import io

path = r'c:\Users\BIMA NUGRAHA\Downloads\web cewek pojil\romantic-website-v2.html'
with io.open(path, 'r', encoding='utf-8') as f:
    content = f.read()

target1 = """<!-- ===========================
     PAGE 3 – GALERI
     =========================== -->
<section id="page3" class="page">
  <div class="card" style="max-width:560px;padding:36px 24px;">
    <p style="font-size:36px; margin-bottom:8px">📸</p>
    <h2 class="p2-title">Galeri Kenangan</h2>
    <div class="divider"></div>
    <p style="font-size:13px; color:var(--text-mid); margin-top:6px;">Buka kedua foto untuk melanjutkan!</p>

<!-- ===========================
     PAGE 4 – TIKET KENCAN
     =========================== -->
<section id="page4" class="page">
  <div class="card p4-card">
    <p style="font-size:36px;margin-bottom:8px">🎟️</p>"""

replacement1 = """<!-- ===========================
     PAGE 4 – BUKU ROMANTIS (NEW)
     =========================== -->
<section id="page4" class="page">
  <div class="card p4-card" style="max-width:560px;padding:36px 24px;">
    <h2 class="p4book-title">Buku Kisah Kita 📖</h2>
    <p class="p4book-sub">Pilih bab yang mau kamu baca hari ini~</p>

    <div class="chapter-grid">
      <button class="chapter-btn" onclick="openBook(1)">
        <span class="ch-emoji">🌸</span>
        <span class="ch-title">Awal Mula</span>
      </button>
      <button class="chapter-btn" onclick="openBook(2)">
        <span class="ch-emoji">✨</span>
        <span class="ch-title">Senyummu</span>
      </button>
      <button class="chapter-btn" onclick="openBook(3)">
        <span class="ch-emoji">🦋</span>
        <span class="ch-title">Hari Bahagia</span>
      </button>
      <button class="chapter-btn" onclick="openBook(4)">
        <span class="ch-emoji">🌈</span>
        <span class="ch-title">Kekuranganku</span>
      </button>
      <button class="chapter-btn" onclick="openBook(5)">
        <span class="ch-emoji">💖</span>
        <span class="ch-title">Untuk Selamanya</span>
      </button>
    </div>
    
    <button class="btn btn-primary" id="btn-to-p5" onclick="goToTiket()" style="margin-top:12px;">Lanjut Pilih Kencan 💑</button>
  </div>
</section>

<!-- Book Modal -->
<div class="book-modal-bg" id="bookModal">
  <div class="book">
    <div class="book-left">
      <div class="book-photo-frame">
        <img id="bookPhoto" src="https://via.placeholder.com/240x320/ffe6f0/c2325a?text=Foto+Kita" alt="Our Photo">
      </div>
    </div>
    <div class="book-spine"></div>
    <div class="book-right">
      <button class="book-close" onclick="closeBook()">✖</button>
      <div class="book-chapter-label" id="bookLabel">Chapter 1</div>
      <div class="book-quote-title" id="bookTitle">Title</div>
      <div class="book-quote-body" id="bookText">Body</div>
      <div class="book-hearts">💕 💗 💞</div>
    </div>
  </div>
</div>

<!-- ===========================
     PAGE 5 – TIKET KENCAN
     =========================== -->
<section id="page5" class="page">
  <div class="card p4-card">
    <p style="font-size:36px;margin-bottom:8px">🎟️</p>"""

if target1 in content:
    content = content.replace(target1, replacement1)
    print("Replaced chunk 1")
else:
    print("Chunk 1 not found")

target2 = """function goToPage2() {
  showPage('page2');
}"""
replacement2 = """function goToSurat() {
  showPage('page2');
}

function goToGaleri() {
  showPage('page3');
}

function goToPage4Book() {
  showPage('page4');
}

function goToTiket() {
  showPage('page5');
}"""
if target2 in content:
    content = content.replace(target2, replacement2)
    print("Replaced chunk 2")
else:
    print("Chunk 2 not found")

target3 = """  // go to ticket
  showPage('page4');
}"""
replacement3 = """  // go to ticket
  showPage('page5');
}"""
if target3 in content:
    content = content.replace(target3, replacement3)
    print("Replaced chunk 3")
else:
    print("Chunk 3 not found")

target4 = """function goToPage3() {
  showPage('page3');
}

/* ============================
   PAGE 3 – ENVELOPE
   ============================ */
function openEnvelope() {
  const env = document.getElementById('envelope');
  const letterContainer = document.getElementById('letterContainer');
  env.classList.add('open');
  
  setTimeout(() => {
    letterContainer.style.display = 'block';
    // Small delay to allow display block to take effect before opacity transition
    setTimeout(() => {
      letterContainer.classList.add('show');
      document.getElementById('btn-to-p4').style.display = 'inline-block';
    }, 50);
  }, 600); // Wait for envelope flap to open
}

function goToPage4() {
  showPage('page4');
}"""
replacement4 = """// Buku Romantis JS
const bookData = {
  1: {
    title: "Awal Mula",
    text: "Masih ingat pertama kali kita saling sapa? Waktu itu rasanya biasa aja, tapi gatau kenapa sekarang jadi orang yang paling aku cari setiap hari. Lucu ya, gimana waktu bisa ngubah segalanya.",
    photo: "https://via.placeholder.com/240x320/ffe6f0/c2325a?text=Foto+Pertama"
  },
  2: {
    title: "Senyummu",
    text: "Satu hal yang paling aku suka dari kamu adalah senyummu. Tiap kali kamu senyum, rasanya beban seharian langsung hilang. Jangan sering cemberut ya, sayang cantiknya hehe.",
    photo: "https://via.placeholder.com/240x320/ffe6f0/c2325a?text=Foto+Senyum"
  },
  3: {
    title: "Hari Bahagia",
    text: "Banyak banget momen manis yang udah kita lewatin. Mungkin hal-hal sederhana kayak jalan bareng atau ngobrol ngalor ngidul. Buat aku, semua itu udah lebih dari cukup asalkan sama kamu.",
    photo: "https://via.placeholder.com/240x320/ffe6f0/c2325a?text=Foto+Manis"
  },
  4: {
    title: "Kekuranganku",
    text: "Aku tahu aku ini jauh dari kata sempurna. Sering ngeselin, kadang ngga peka, atau bikin kamu sebel. Makasih ya udah mau sabar dan nerima aku apa adanya selama ini.",
    photo: "https://via.placeholder.com/240x320/ffe6f0/c2325a?text=Foto+Berdua"
  },
  5: {
    title: "Untuk Selamanya",
    text: "Aku ngga tau ke depannya bakal kayak gimana. Tapi satu hal yang pasti, aku pengen terus bikin kenangan indah bareng kamu. Semoga kita bisa ngelewatin semuanya sama-sama ya. Love you. 💗",
    photo: "https://via.placeholder.com/240x320/ffe6f0/c2325a?text=Foto+Favorit"
  }
};

function openBook(chapter) {
  const data = bookData[chapter];
  document.getElementById('bookLabel').textContent = "Bagian " + chapter;
  document.getElementById('bookTitle').textContent = data.title;
  document.getElementById('bookText').textContent = data.text;
  document.getElementById('bookPhoto').src = data.photo;
  document.getElementById('bookModal').classList.add('show');
}
function closeBook() {
  document.getElementById('bookModal').classList.remove('show');
}"""
if target4 in content:
    content = content.replace(target4, replacement4)
    print("Replaced chunk 4")
else:
    print("Chunk 4 not found")

with io.open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('Script finished')
