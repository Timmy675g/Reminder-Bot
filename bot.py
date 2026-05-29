import discord
from discord.ext import commands, tasks
from config import TOKEN
import logic
import datetime

intents = discord.Intents.default()
intents.message_content = True  # Diperlukan untuk mendapatkan konten pesan
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Bot {bot.user} telah berhasil masuk!')
    periksa_pengingat.start()
    
@tasks.loop(seconds=30) # Basically checks every 30 seconds
async def periksa_pengingat():
    sekarang = datetime.datetime.now()
    
    # logic.py list checker
    for pengingat in logic.daftar_pengingat:
        if sekarang >= pengingat['waktu']:
            user = await bot.fetch_user(pengingat['user_id'])
            if user:
                await user.send(f"Pengingat: {pengingat['pesan']}")
                
            logic.daftar_pengingat.remove(pengingat)
            
# Command for user to make a new Reminder

@bot.command(name='reminder')
async def reminder(ctx, tanggal: str, jam: str, *, pesan: str):
    # Use command format like: !reminder 2026-03-07 14:27 Meeting with team
    try:
        waktu = f"{tanggal} {jam}"
        logic.tambah_pengingat(ctx.author.id, waktu, pesan)
        await ctx.send(f"Hi! Pengingatmu telah dibuat untuk waktu {waktu} dengan pesan: {pesan}")
    except ValueError:
        await ctx.send("Format waktu tidak valid! Gunakan format: YYYY-MM-DD HH:MM atau YYYY-MM-DD HH:MM:SS")
        
bot.run(TOKEN)