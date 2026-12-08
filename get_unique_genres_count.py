import pandas as pd
from collections import defaultdict

def blank():
    return 0

def main():
    genre_counts=defaultdict(blank)
    games_df=pd.read_excel("Data/Game_Awards_Data_and_RAWG_2026.xlsx")
    games_df=games_df.drop_duplicates(subset=['Nominee'])

    for index,row in games_df.iterrows():
        print("Genres",row["Genres"])
        genres=row["Genres"].split(",")
        for genre in genres:
            genre_counts[genre]+=1
    genres_df=pd.DataFrame(genre_counts.items(),columns=["Genre","Count"])
    genres_df=genres_df.sort_values(by="Count",ascending=False)
    genres_df.to_excel("Data/Game_Awards_Genre_Counts.xlsx")
    

if __name__=="__main__":
    main()