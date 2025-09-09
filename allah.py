#jpg

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, MultipleLocator

surah_names = [
    "Al-Fatiha (1)", "Al-Baqarah (2)", "Aali Imran (3)", "An-Nisa' (4)", "Al-Ma'idah (5)", "Al-An'am (6)",
    "Al-A'raf (7)", "Al-Anfal (8)", "At-Tawbah (9)", "Yunus (10)", "Hud (11)", "Yusuf (12)", "Ar-Ra'd (13)",
    "Ibrahim (14)", "Al-Hijr (15)", "An-Nahl (16)", "Al-Isra (17)", "Al-Kahf (18)", "Maryam (19)", "Ta-Ha (20)",
    "Al-Anbiya (21)", "Al-Hajj (22)", "Al-Mu'minun (23)", "An-Nur (24)", "Al-Furqan (25)", "Ash-Shu'ara (26)",
    "An-Naml (27)", "Al-Qasas (28)", "Al-Ankabut (29)", "Ar-Rum (30)", "Luqman (31)", "As-Sajda (32)", "Al-Ahzab (33)",
    "Saba (34)", "Fatir (35)", "Ya-Sin (36)", "As-Saffat (37)", "Sad (38)", "Az-Zumar (39)", "Ghafir (40)", "Fussilat (41)",
    "Ash-Shura (42)", "Az-Zukhruf (43)", "Ad-Dukhan (44)", "Al-Jathiya (45)", "Al-Ahqaf (46)", "Muhammad (47)",
    "Al-Fath (48)", "Al-Hujurat (49)", "Qaf (50)", "Adh-Dhariyat (51)", "At-Tur (52)", "An-Najm (53)", "Al-Qamar (54)",
    "Ar-Rahman (55)", "Al-Waqi'ah (56)", "Al-Hadid (57)", "Al-Mujadilah (58)", "Al-Hashr (59)", "Al-Mumtahanah (60)",
    "As-Saff (61)", "Al-Jumu'ah (62)", "Al-Munafiqun (63)", "At-Taghabun (64)", "At-Talaq (65)", "At-Tahrim (66)",
    "Al-Mulk (67)", "Al-Qalam (68)", "Al-Haqqah (69)", "Al-Maarij (70)", "Nuh (71)", "Al-Jinn (72)", "Al-Muzzammil (73)",
    "Al-Muddaththir (74)", "Al-Qiyamah (75)", "Al-Insan (76)", "Al-Mursalat (77)", "An-Naba (78)", "An-Nazi'at (79)", "Abasa (80)",
    "At-Takwir (81)", "Al-Infitar (82)", "Al-Mutaffifin (83)", "Al-Inshiqaq (84)", "Al-Buruj (85)", "At-Tariq (86)",
    "Al-A'la (87)", "Al-Ghashiyah (88)", "Al-Fajr (89)", "Al-Balad (90)", "Ash-Shams (91)", "Al-Lail (92)",
    "Ad-Duha (93)", "Ash-Sharh (94)", "At-Tin (95)", "Al-Alaq (96)", "Al-Qadr (97)", "Al-Bayyinah (98)",
    "Az-Zalzalah (99)", "Al-Adiyat (100)", "Al-Qari'ah (101)", "At-Takathur (102)", "Al-Asr (103)", "Al-Humazah (104)",
    "Al-Fil (105)", "Quraish (106)", "Al-Ma'un (107)", "Al-Kawthar (108)", "Al-Kafirun (109)", "An-Nasr (110)",
    "Al-Masad (111)", "Al-Ikhlas (112)", "Al-Falaq (113)", "An-Nas (114)"
]

surah_numbers = list(range(1, 115))
verse_numbers = [7, 286, 200, 176, 120, 165, 206, 75, 129, 109, 123, 111, 43, 52, 99, 128, 111, 110, 98, 135,
                 112, 78, 118, 64, 77, 227, 93, 88, 69, 60, 34, 30, 73, 54, 45, 83, 182, 88, 75, 85, 54, 53,
                 89, 59, 37, 35, 38, 29, 18, 45, 60, 49, 62, 55, 78, 96, 29, 22, 24, 13, 14, 11, 11, 18, 12,
                 12, 30, 52, 52, 44, 28, 28, 20, 56, 40, 31, 50, 40, 46, 42, 29, 19, 36, 25, 22, 17, 19, 26,
                 30, 20, 15, 21, 11, 8, 8, 19, 5, 8, 8, 11, 11, 8, 3, 9, 5, 4, 7, 3, 6, 3, 5, 4, 5, 6]

groups = [
    [1, 2, 7, 6, 5, 1],
    [8, 9, 26, 20, 23, 27, 28, 37, 43, 55, 56, 96, 114, 113, 112, 108, 103, 97, 73, 66, 65, 63, 62, 60, 49, 41, 32, 13,
     8],
]

plt.figure(figsize=(12, 8))
plt.scatter(surah_numbers, verse_numbers, marker='o', color='green', s=20, label="Surat Number & Verse Numbers")
plt.gca().invert_xaxis()

colors = ['lightgreen', 'lightgreen']

for group, color in zip(groups, colors):
    x = [surah for surah in group]
    y = [verse_numbers[surah - 1] for surah in group]
    plt.fill(x, y, color=color, alpha=0.3)
    plt.plot(x, y, color='black', linewidth=1.5)

ax = plt.gca()

ax.xaxis.set_major_locator(MaxNLocator(integer=True, prune='lower'))
ax.yaxis.set_major_locator(MaxNLocator(integer=True))

ax.xaxis.set_minor_locator(MultipleLocator(1))
ax.yaxis.set_minor_locator(MultipleLocator(10))

ax.grid(True, which='major', linestyle='-', linewidth=0.8, color='gray', alpha=0.5)
ax.grid(True, which='minor', linestyle=':', linewidth=0.5, color='gray', alpha=0.2)

plt.xlabel('Surah Number', fontsize=14)
plt.ylabel('Number of Verses', fontsize=14)
plt.title('Graphical Representation of Surahs and Verses', fontsize=16)

plt.xticks(ticks=surah_numbers, labels=surah_names, rotation=90, fontsize=8)

plt.legend()
plt.tight_layout()

# Save the plot as a JPG file
plt.savefig('surah_verse_representation.jpg', format='jpeg', dpi=300, bbox_inches='tight')
print("Graph saved as 'surah_verse_representation.jpg'")

# Optionally, you can still display it
plt.show()