import pandas as pd
import time
import random

all_data = []

links = [
    "https://fbref.com/en/squads/ecd11ca2/2024-2025/matchlogs/c26/schedule/Galatasaray-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/4b5ddee5/2024-2025/matchlogs/c26/schedule/Hatayspor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/5700c020/2024-2025/matchlogs/c26/schedule/Konyaspor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/d143cf0a/2024-2025/matchlogs/c26/schedule/Adana-Demirspor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/f622e63c/2024-2025/matchlogs/c26/schedule/Rizespor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/7c81865f/2024-2025/matchlogs/c26/schedule/Gaziantep-FK-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/ae1e2d7d/2024-2025/matchlogs/c26/schedule/Fenerbahce-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/d6ffefd1/2024-2025/matchlogs/c26/schedule/Kasimpasa-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/076128d7/2024-2025/matchlogs/c26/schedule/Alanyaspor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/5ac76942/2024-2025/matchlogs/c26/schedule/Antalyaspor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/0f9294bd/2024-2025/matchlogs/c26/schedule/Besiktas-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/77356e9e/2024-2025/matchlogs/c26/schedule/Samsunspor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/8d3992fd/2024-2025/matchlogs/c26/schedule/BB-Bodrumspor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/e83a6881/2024-2025/matchlogs/c26/schedule/Eyupspor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/c63f6c0c/2024-2025/matchlogs/c26/schedule/Sivasspor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/c8ad3091/2024-2025/matchlogs/c26/schedule/Trabzonspor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/1f33fbc7/2024-2025/matchlogs/c26/schedule/Kayserispor-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/7455853d/2024-2025/matchlogs/c26/schedule/Goztepe-Scores-and-Fixtures-Super-Lig",
    "https://fbref.com/en/squads/bff39cf5/2024-2025/matchlogs/c26/schedule/Istanbul-Basaksehir-Scores-and-Fixtures-Super-Lig"
]

for i in range(len(links)):
    try:
        # Tablo
        tables = pd.read_html(f'{links[i]}', attrs={"id": "matchlogs_for"})
        if len(tables) == 0:
            print(f"Tablo bulunamadı: {links[i]}")
            continue

        df = tables[0]

        # Gereksiz sütunları kaldır
        df.drop(["Attendance", "Notes", "Match Report"], axis=1, inplace=True, errors="ignore")

        # Takım adını URL'den çıkart
        parts = links[i].split('/')
        team_part = parts[-1]
        team = team_part.split('-')[0]
        df["Team"] = team

        all_data.append(df)

        print(f"{i+1}/{len(links)} tamamlandı: {team}")

        # Random bekleme
        wait = random.uniform(5, 13)
        print(f"{wait:.2f} saniye bekleniyor")
        time.sleep(wait)

    except Exception as e:
        print(f"Hata {i+1}. linkte ({links[i]}): {e}")
        continue

# Tüm DataFrame'leri birleştir
if len(all_data) > 0:
    final_df = pd.concat(all_data, ignore_index=True)
    final_df.to_csv("superlig_matchlogs_all.csv", index=False, encoding="utf-8-sig")
    print(f"\nTüm veriler kaydedildi ({len(final_df)} satır).")
else:
    print("\nHiç veri çekilemedi")
