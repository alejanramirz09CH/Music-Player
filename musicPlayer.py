import flet as ft
import flet_audio as fta
 
def main(page: ft.Page):
    page.title = "Music Player"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.bgcolor = ft.Colors.GREEN_200
 
    playlist = [
        {"title": "Banda de Camión", "artist": "El Alfa", "album": "Banda de Camión", "src": "audio/bandadecamion.mp3"},
        {"title": "Debate de 4", "artist": "Romeo Santos", "album": "Formula Vol. 1", "src": "audio/debatede4.mp3"},
        {"title": "Wao Que Movie", "artist": "Musicologo El Libro", "album": "Musicologo El Libro", "src": "audio/quemovie.mp3"},
        {"title": "You Rock My World", "artist": "Michael Jackson", "album": "Invincible", "src": "audio/rockmyworld.mp3"},
        {"title": "Soberbio", "artist": "Romeo Santos", "album": "Formula Vol. 1", "src": "audio/soberbio.mp3"},
    ]
 

    currentSong = {"index": 0}
    estaPlaying = {"value": False}
 
    audio = fta.Audio(src=playlist[0]["src"], volume=1)
    page.overlay.append(audio)
 
    title = ft.Text(size=20, weight="bold", color=ft.Colors.BLACK)
    artist = ft.Text(color=ft.Colors.BLACK87)
    album = ft.Text(color=ft.Colors.BLACK87)
 
    def change_volume(e):
        audio.volume = volume.value
 
    volume = ft.Slider(min=0, max=1, value=1, divisions=10, on_change=change_volume)
 

    def update_song():
        song = playlist[currentSong["index"]]
        title.value = f"Title: {song['title']}"
        artist.value = f"Artist: {song['artist']}"
        album.value = f"Album: {song['album']}"
        audio.src = song["src"]
        page.update()

        
    async def playandpause_play(e):
        if estaPlaying["value"]:
            await audio.pause()
            estaPlaying["value"] = False
        else:
            await audio.play()
            estaPlaying["value"] = True
 
    async def next_song(e):
        currentSong["index"] = (currentSong["index"] + 1) % len(playlist)
        update_song()
        await audio.play()
        estaPlaying["value"] = True
 
    async def last_song(e):
        currentSong["index"] = (currentSong["index"] - 1) % len(playlist)
        update_song()
        await audio.play()
        estaPlaying["value"] = True
 
    controles = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.IconButton(icon=ft.Icons.SKIP_PREVIOUS, on_click=last_song),
            ft.IconButton(icon=ft.Icons.PLAY_ARROW, on_click=playandpause_play),
            ft.IconButton(icon=ft.Icons.SKIP_NEXT, on_click=next_song),
        ],
    )
 
    page.add(title, artist, album, controles, volume)
    update_song()
 
ft.run(main=main, assets_dir="assets")

