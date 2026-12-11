import libtorrent as lt
import time
import sys
import os

# 1. Create torrent
fs = lt.file_storage()
lt.add_files(fs, "./test.txt")
t = lt.create_torrent(fs)
t.add_tracker("udp://tracker.publicbt.com:80")
t.set_creator("My Torrent")
t.set_comment("Test torrent")

lt.set_piece_hashes(t, ".")
torrent = t.generate()

with open("mytorrent.torrent", "wb") as f:
    f.write(lt.bencode(torrent))

# 2. Setup session and add torrent for seeding
ses = lt.session()
ses.listen_on(6881, 6891)

info = lt.torrent_info("mytorrent.torrent")
params = {
    'ti': info,
    'save_path': os.path.abspath('.'),
    'storage_mode': lt.storage_mode_t.storage_mode_sparse,
    'flags': lt.add_torrent_params_flags_t.flag_seed_mode
}

h = ses.add_torrent(params)

# 3. Loop to monitor seeding status
print("Seeding...")
state_str = ['queued', 'checking', 'downloading metadata', 'downloading',
             'finished', 'seeding', 'allocating', 'checking fastresume']

while True:
    s = h.status()
    print('\r%.2f%% complete (down: %.1f kB/s up: %.1f kB/s peers: %d) %s' % (
        s.progress * 100, s.download_rate / 1000, s.upload_rate / 1000,
        s.num_peers, state_str[s.state]), end=' ')
    sys.stdout.flush()
    time.sleep(1)
