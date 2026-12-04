🎯 Project: Student Management System (File + Dictionary CRUD)
Keno ei example? Real duniya te student data, inventory, contact book — sob same pattern. Ekbar bujhle sob jaygay apply korte parben.


📁 Step 0: Folder Structure (Production standard)

student_crud/
├── data/
│   └── students.json        ← data file (dictionary save hobe)
├── src/
│   ├── __init__.py
│   ├── storage.py           ← file read/write logic
│   └── crud.py              ← CRUD operations
└── main.py                  ← entry point

Production rule: data, logic, entry point — alada folder. Ei ta na korle boro project e sob ghulie jay.

📄 Step 1: Data File (data/students.json)
প্রোডাকশনে একটি খুব গুরুত্বপূর্ণ ডিজাইন ডিসিশন হলো: ফাইলের ভেতর ডেটা list[dict] আকারে রাখবো, নাকি dict[str, dict] (ID-Keyed Dictionary) আকারে রাখবো?
 - যদি list আকারে রাখো, তবে ১০,০০০ প্রোডাক্ট থেকে একটি প্রোডাক্ট খুঁজে আপডেট বা ডিলিট করতে পুরো লিস্টে লুপ চালাতে হবে—যার টাইম কমপ্লেক্সিটি $O(n)$ (স্লো)।
 - কিন্তু যদি প্রোডাক্টের id বা sku-কে মেইন ডিকশনারির Key বানিয়ে রাখো, তবে ১০ লাখ ডেটা থাকলেও যেকোনো ডেটা খুঁজে বের করা, আপডেট করা বা ডিলিট করতে সময় লাগবে মাত্র $O(1)$ (ইনস্ট্যান্ট, হ্যাশ-টেবিল লুকআপ)

📦 Step 2: src/storage.py — File Read/Write Layer
⚙️ Step 3: src/crud.py — CRUD Logic
🚀 Step 4: main.py — Entry Point (Demo)