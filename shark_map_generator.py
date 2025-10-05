import pandas as pd
import folium
from folium.plugins import HeatMap

# CSV dosyanı yükle. Dont forget use your file directory
df = pd.read_csv(r"C:/Users/Alperen/Desktop/sharks.csv")

# Türlere özel resim URL’leri
species_images = {
    "Great White Shark": "https://upload.wikimedia.org/wikipedia/commons/5/56/White_shark.jpg",
    "Tiger Shark": "https://upload.wikimedia.org/wikipedia/commons/5/5b/Tiger_shark.jpg",
    "Bull Shark": "https://upload.wikimedia.org/wikipedia/commons/3/35/Bull_shark.jpg",
    "Hammerhead Shark": "https://upload.wikimedia.org/wikipedia/commons/7/7c/Hammerhead_shark.jpg",
    "Mako Shark": "https://upload.wikimedia.org/wikipedia/commons/4/44/Mako_shark.jpg",
    "Whale Shark": "https://upload.wikimedia.org/wikipedia/commons/f/f6/Whale_Shark.JPG",
    "Blue Shark": "https://upload.wikimedia.org/wikipedia/commons/2/28/Blue_shark.jpg",
    "Sandbar Shark": "https://upload.wikimedia.org/wikipedia/commons/0/07/Sandbar_shark.jpg",
    "Lemon Shark": "https://upload.wikimedia.org/wikipedia/commons/c/c4/Lemon_shark.jpg",
    "Blacktip Shark": "https://upload.wikimedia.org/wikipedia/commons/d/d3/Blacktip_Shark.jpg"
}

# Haritayı başlat
lat_mean = df['latitude'].mean()
lon_mean = df['longitude'].mean()
m = folium.Map(
    location=[lat_mean, lon_mean],
    zoom_start=2,
    tiles=None
)

# Özel tile ekle (sağ üstte Spceinator)
folium.TileLayer(
    tiles="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
    attr="Spceinator",
    name="Spceinator",
    control=True
).add_to(m)

# Daha canlı renkler için gradient tanımla
gradient = {0.0: 'blue', 0.2: 'lime', 0.4: 'yellow', 0.6: 'orange', 0.8: 'red', 1.0: 'darkred'}

# HeatMap ekle (canlı renk ve düşük popülasyon görünürlüğü)
heat_data = df[['latitude', 'longitude']].values.tolist()
HeatMap(
    heat_data, 
    radius=20,      # nokta boyutu biraz büyüdü
    blur=25,        # bulanıklık arttı
    max_zoom=5,
    min_opacity=0.4,  # düşük yoğunluklar görünür
    gradient=gradient
).add_to(m)

# Popup için CircleMarker ekle (saydam)
for _, row in df.iterrows():
    img_url = species_images.get(row['species'], "")
    popup = folium.Popup(f"""
    <b>Tür:</b> {row['species']}<br>
    <b>Tarih:</b> {row['timestamp']}<br>
    <b>Koordinat:</b> ({row['latitude']:.3f}, {row['longitude']:.3f})<br>
    <img src="{img_url}" width="150">
    """, max_width=250)
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=3,
        color='transparent',
        fill=True,
        fill_color='transparent',
        fill_opacity=0,
        popup=popup
    ).add_to(m)

# LayerControl ekle
folium.LayerControl(collapsed=False).add_to(m)

# Haritayı kaydet
m.save("shark_heatmap_popup_colorful.html")

print("✅ Canlı renkli HeatMap + Popup haritası oluşturuldu: shark_heatmap_popup_colorful.html")
