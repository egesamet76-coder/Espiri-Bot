import os
import random
import discord

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

ESPRILER = [
    "Neden bilgisayar soğuk almaz? Çünkü Windows'u hep açıktır.",
    "Matematik kitabı neden üzgün? Çünkü bir sürü problemi var.",
    "Telefonum bana küstü. Şarjı bitti, bir daha konuşmuyor.",
    "Programcı markete gitmiş. Eşi 'Bir ekmek al, yumurta varsa 6 tane al' demiş. Adam 6 ekmekle dönmüş.",
    "Saat neden hep yorgun? Çünkü sürekli çalışıyor.",
    "Hayatta en sevdiğim şey uyku. Çünkü o zaman kimse bana ders çalış demiyor.",
    "Kedi neden bilgisayarı sever? Çünkü fare var.",
    "Diyete başladım. İlk gün çok zordu, çünkü buzdolabı beni çağırıp durdu.",
    "Sabah alarmı kapattım. Sonra alarm beni kapattı: işe geç kaldın.",
    "Ağaç neden internete bağlanamaz? Çünkü hep dalda kalır.",
    "Wi-Fi şifresini unuttum. Şimdi komşu benden daha iyi internet kullanıyor.",
    "Pazartesi neden kötü? Çünkü hafta sonu bitmiş oluyor.",
    "Çay mı kahve mi? Çay. Çünkü kahve ciddi, çay sohbet.",
    "Param yok ama umudum var. Umut da banka kartıyla çekilmiyor.",
    "Ayakkabı almaya gittim, bana 'numaranız kaç?' dedi. Telefon numaramı verdim, utandım.",
    "Telefonda şarj yüzde 1. Ben de yüzde 1 ile hayata tutunuyorum.",
    "Okula neden gidilir? Teneffüs için.",
    "Müzik dinlerken kulaklığı takarım ki kimse duymasın. Sonra kendi sesime kendim şarkı söylerim.",
    "Pilot uçağı neden evde unutmaz? Çünkü uçak zaten onu bekler.",
    "Okul bahçesinde tekrar tekrar aynı soruyu sordum. Cevap hâlâ 'hocaya sor'.",
    "Dondurma neden üzgün? Çünkü herkes ona yalayıp geçiyor.",
    "Hesap makinesi ile arkadaş oldum. Hep güvenilir, hiç yanlış yapmıyor.",
    "Yarın erken kalkacağım diye gece 3'e kadar telefona baktım. Plan mükemmel gidiyor.",
    "Bugün spora başlayacaktım. Sonra spor ayakkabıları baktı, ben de baktım, vazgeçtik.",
    "Karpuz seçmek ve sevgili seçmek aynı şey: içinde ne var bilmiyorsun.",
    "Yağmur yağıyor. Şemsiyem yok. Ama ıslanmak da bir stil.",
    "Pizza dilimlerken matematiği öğrendim: herkes bir dilim ister, ben ikisini.",
    "Uyku bana, ben uykuya aşığım. Ama alarm araya girdi.",
    "Hayat bir oyun. Ben hâlâ eğitim bölümündeyim.",
    "Telefonuma 'ne yapıyorsun' diye sordum. 'Seni izliyorum' dedi. Kamera kapağı almam lazım.",
]

@client.event
async def on_message(message):
    if message.author.bot:
        return
    if message.content.lower().startswith("!espri"):
        await message.channel.send(random.choice(ESPRILER))

client.run(os.environ["TOKEN"])
