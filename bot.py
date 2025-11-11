import discord
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')
@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir kirliliği azaltma sohbet botuyum!')
@bot.command()
async def çevre_nedir(ctx):
    await ctx.send(f'çevre hepimimizin bulunduğu bölgenin yakınlarındaki alanlarıdr{bot.user}')
@bot.command()
async def çeveyi_nasıl_koruruz(ctx):
    await ctx.send(f'çevreyi yerlere çöp atmayarak ve doğayı kirletmeyerek koruyabiliriz{bot.user}')
@bot.command()
async def çevreyi_kirletirsek_neler_olur(ctx):
    await ctx.send(f'çevreyi kirletirsek doğadaki bir çok canlının yaşamaını tehlikeye atmış oluruz{bot.user}')
@bot.command()
async def
f çevreyi_kirletirsek_neler_olur(ctx):
    await ctx.send(f'çevreyi kirletirsek doğadaki bir çok canlının yaşamaını tehlikeye atmış oluruz{bot.user}')
@bot.command()
async def çevreyi_kirletirsek_neler_olur_sorusuna_örnek_nelerdir(ctx):
    await ctx.send(f'mesela sakızların doğaya atan insanlar yüzünden kuşlar o sakızları yrmrk sanıp yemekte sonra o sakızlar kuşların gagalarına yapışıyor ve kuşların su içmesini engelliyor{bot.user}')
@bot.command()
async def kötü_durumda_olan_bir_çevre_kirliliğini_nasıl_düzeltebiliriz(ctx):
    await ctx.send(f'o çevrdeki bütün çöpleri toplayarak çevredeki kirliliği azlatabiliriz fakat egzoz gazlatı gibi sorunları eğer havaya bulaştı ise düzeltemeyiz{bot.user}')
@bot.command()
async def heh(ctx, count_heh = 5):
    
    await ctx.send("he" * count_heh)




















bot.run("GİZLİ TOKEN BURAYA")
