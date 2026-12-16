from pathlib import Path
import hashlib, json, os, re, zipfile
releases = {'v0.9.18': ('panda-seasons', 'panda-seasons-full-0.9.18.zip', {'panda-seasons-0.9.18.zip': 'c57e4b6478b689e9808ed9b8dea588636e3755182551a1ea610ba8c71a344150', 'panda-seasons-update.json': '059200c71dd83f572f4000d610775ac3000b65de20bdb44af5cedd10cd90b6f0', 'panda-seasons-full-0.9.18.zip': 'c57e4b6478b689e9808ed9b8dea588636e3755182551a1ea610ba8c71a344150'}), 'free-v1.1.2': ('panda-seasons-free', 'panda-seasons-lite-1.1.2.zip', {'panda-seasons-free-1.1.2-wordpress-org.zip': 'de5ff8c0ba5722354b8b3838daf4069c31be0734fb685859d2f6dcf5d65b1690', 'panda-seasons-free-update.json': '6d04953c6055d7f5f37cc35af5092fea1292c5bf01d57a81c964adf19d9aa574', 'panda-seasons-lite-1.1.2.zip': 'eca0b2ccb30883a9ccd030098a024592ef574155c846187f8a676b1ae2bf62d3', 'panda-seasons-free-1.1.2.zip': 'eca0b2ccb30883a9ccd030098a024592ef574155c846187f8a676b1ae2bf62d3', 'panda-seasons-lite-1.1.2-wordpress-org.zip': 'de5ff8c0ba5722354b8b3838daf4069c31be0734fb685859d2f6dcf5d65b1690'})}
slug, filename, hashes = releases[os.environ['GITHUB_REF_NAME']]
out = Path('verified-packages')
out.mkdir(exist_ok=True)
for name, digest in hashes.items():
    path = out / name
    if name.endswith('.json'):
        path.write_text((Path('release-metadata') / name).read_text())
    else:
        with zipfile.ZipFile(path, 'w') as archive:
            for f in sorted(Path(slug).rglob('*'),key=str):
                if not f.is_file():
                    continue
                data = f.read_bytes()
                if 'wordpress-org' in name:
                    if f.suffix in ('.po','.mo') or f.name in ['class-panda-public-bootstrap.php','class-panda-public-updater.php']:
                        continue
                    if f.name == 'panda-seasons-free.php':
                        data = re.sub(rb'// Included only.*?(?=/\*\* Load the editor)',b'',data,flags=re.S)
                item = zipfile.ZipInfo(str(f),(2026,12,16,10,0,0))
                item.external_attr = 0o100644 << 16
                archive.writestr(item,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(name)
    print('Verified',name)
