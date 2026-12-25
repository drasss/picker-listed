import streamlit as st
import random
import pandas as pd
import numpy as np

st.set_page_config(layout="wide")

df_pd=pd.read_csv("data/lol_champions.csv",sep=";")
df=df_pd.to_numpy()

st.title("Champion random")

pick,param,data=st.tabs(["Tire au hasard","Paramètres","Données"])
## ------------------------- param
## --------------- Champ
champ=param.expander("Exclure des champions")
param_col_champ=champ.columns(4)
champ_data=np.array(df[:,0])

champ_select=[param_col_champ[i%4].checkbox(champ_data[i],value=1,key='champ'+str(i)) for i in range(len(df))]
## --------------- Role
role=param.expander("Filtrer selon la classe du champion (ex : Mage, assassin, etc...)")
param_col_role=role.columns(6)
role_data=np.array(["Mage","Combattant","Assassin","Tank","Tireur","Support"])

role_select=[param_col_role[i].checkbox(role_data[i],value=1,key='role'+str(i)) for i in range(6)]


## --------------- Poste
poste=param.expander("Filtrer selon le poste du champion (Mage, Combattant, Assassin, Tank, Tireur, Support)")
param_col_poste=poste.columns(5)
poste_data=np.array(["Top","Jungle","Mid","Adc","Support"])

poste_select=[param_col_poste[i].checkbox(poste_data[i],value=1,key='poste'+str(i)) for i in range(5)]


## --------------- number
nb_col,delete=param.columns([1,7])
nb=nb_col.number_input("Combien de champions choisir ?",value=1)

## ------------------------- pick
pick_col=pick.columns([1,1,8])
start_shuffle=pick_col[0].button("Tirer au hasard")
show_shuffle=pick_col[1].button("Montrer les choix")
if start_shuffle:
    pool=df[np.where(np.isin(df[:,0],champ_data[champ_select]) & np.isin(df[:,1],role_data[role_select]) & np.isin(df[:,-1],poste_data[poste_select]))]
    np.random.shuffle(pool)
    if nb > len(pool):
        st.text("Il n'y a pas assez de champions qui remplissent ces critères, revois les paramètres !")
    else :
        if nb==1:
            pick.write(str(pool[0,0]))
        else: 
            for i in range(len(pool[:nb,0])):
                pick.write(str(i+1)+" : "+str(pool[i,0]))

if show_shuffle:
    pool=df[np.where(np.isin(df[:,0],champ_data[champ_select]) & np.isin(df[:,1],role_data[role_select]) & np.isin(df[:,-1],poste_data[poste_select]))]
    pick.write(pd.DataFrame(np.sort(pool[:,0]),columns=["Nom"],index=np.arange(1,len(pool[:,0])+1)))

## ------------------------- data
data.write("Les données utilisées pour trier et filtrer les champions sont récupérées a partir de deux sources")
data.page_link("https://wiki.leagueoflegends.com/en-us/List_of_champions_by_draft_position",label="Les postes sont pris d'ici")
data.page_link("https://www.kaggle.com/datasets/emirdm/league-of-legends-champions-data?resource=download",label="Les roles sont pris d'ici")
data.write("A partir de ces données, tout a été recompilé pour donner le tableau de données suivant. Il y a des nuances dans les roles et les postes, votre compréhension des choix a faire est attendue")
data.write(df_pd)

