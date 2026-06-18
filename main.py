import yt_dlp
#pip install -U yt-dlp
# if it doesn't download try updating yt_dlp
audio = {
        'format': 'bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
            }],
        }

video = {
        # 'best' pulls the absolute highest quality stream combo
        'format': 'bestvideo+bestaudio/best', 
        # Defines how the file is named: "Video Title.extension"
        'outtmpl': '%(title)s.%(ext)s',       
        }
def download_youtube_video(video_url,ydl_opts):
    try:
        print("Starting download...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])
        print("Download completed successfully!")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    choice = input("audio or video (type v or a) : ")
    if choice.lower() == "a" or choice.lower() == "audio":
        url = input("Enter the YouTube video URL: ")
        download_youtube_video(url,audio)
    else:
        url = input("Enter the YouTube video URL: ")
        download_youtube_video(url,video)

