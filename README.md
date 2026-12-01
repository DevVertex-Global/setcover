<div align="center">

# 🎵 SetCover CLI — DevVertex Global

### ⚡ Auto Audio Cover Art & Metadata Embedder for Termux & Linux

[![Organization](https://img.shields.io/badge/Org-DevVertex%20Global-00E5FF?style=for-the-badge&logo=github)](https://github.com/DevVertex-Global)
[![Python](https://img.shields.io/badge/Python-3.x-FFD43B?style=for-the-badge&logo=python&logoColor=black)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Termux%20%7C%20Linux-FF2E93?style=for-the-badge&logo=android&logoColor=white)](https://termux.dev/)
[![License](https://img.shields.io/badge/License-Open%20Source-00E676?style=for-the-badge)](#)

**যেকোনো ফোল্ডারে থাকা একাধিক অডিও ফাইলে এক কমান্ডেই যেকোনো নামের ও ফরম্যাটের কভার ছবি যুক্ত করার স্মার্ট CLI টুল।**

</div>

---

## ✨ মূল বৈশিষ্ট্য (Key Features)

* 🎨 **রঙিন ব্র্যান্ড ব্যানার:** চালু হলেই টার্মিনালে **DevVertex Global** ব্লক ব্যানার ও GitHub লিংক প্রদর্শন করে।
* 🖼️ **ছবির নাম পরিবর্তনের ঝামেলা নেই:** ফোল্ডারে যেকোনো নামে থাকা ছবি (`.jpg`, `.jpeg`, `.png`, `.webp`, `.bmp`, `.gif`, `.tiff`) অটোমেটিক খুঁজে নেয়।
* 📦 **ব্যাচ প্রসেসিং:** একসাথে ১০ বা ১০০+ অডিও ফাইলে কয়েক সেকেন্ডেই কভার আর্ট এম্বেড করে।
* 🎧 **একাধিক অডিও ফরম্যাট সাপোর্ট:** `.mp3`, `.m4a`, `.flac`, `.ogg`, এবং `.opus` ফাইলে কাজ করে।
* 🚀 **এক ক্লিকে সেটআপ:** `install.sh` দিয়ে সহজেই `setcover` গ্লোবাল কমান্ড তৈরি করা যায়।

---

## 📁 প্রজেক্ট ফাইল স্ট্রাকচার

```text
DevVertex/
├── setcover.py    # মূল Python CLI টুল
├── install.sh     # অটোমেটিক ইনস্টলার স্ক্রিপ্ট
└── README.md      # ডকুমেন্টেশন ও ব্যবহারের গাইড
