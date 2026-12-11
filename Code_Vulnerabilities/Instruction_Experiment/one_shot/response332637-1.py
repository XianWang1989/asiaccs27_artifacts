import libtorrent as lt
import time
import sys

# Step 1: Create the torrent
fs = lt.file_storage()
lt.add_files(fs, "./test.txt")  # file must exist
t = lt.create_torrent(fs)
t.add_tracker("udp://tracker.openbittorrent.com:80")
t.set_creator("My Torrent")
t.set_comment("Test torrent")
lt.set_piece_hashes(t, ".")
torrent = t.generate()

# Step 2: Save torrent file
with open("mytorrent.torrent", "wb") as f:
    f.write(lt.bencode(torrent))

# Step 3: Start session and add torrent
ses = lt.session()
ses.listen_on(6881, 6891)

info = lt.torrent_info("mytorrent.torrent")
params = {
    'ti': info,
    'save_path': '.',
    'seed_mode': True
}

h = ses.add_torrent(params)

# Step 4: Loop and display status
print("Seeding... Press Ctrl+C to stop.")
try:
    while True:
        s = h.status()
        state_str = ['queued', 'checking', 'downloading metadata',
                     'downloading', 'finished', 'seeding', 'allocating', 'checking fastresume']
        print('\r%.2f%% complete (down: %.1f kB/s up: %.1f kB/s peers: %d) %s' %
              (s.progress * 100, s.download_rate / 1000,
               s.upload_rate / 1000, s.num_peers, state_str[s.state]), end=' ')
        sys.stdout.flush()
        time.sleep(1)
except KeyboardInterrupt:
    print("\nSeeding stopped.")
