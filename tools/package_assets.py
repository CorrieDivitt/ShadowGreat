"""package_assets.py - which pictures may go into a Shadowgreat package.

Used by tools/package.py (Windows zip) and tools/package_appimage.py (Linux).

nesrecomp and recomp-ui are shared by many recomps, and their repositories
carry pictures that aren't ours to share: console logos, a photo of the NES
pad, box art of other games, screenshots of other games. Shadowgreat 1.1.0
shipped them because the packagers copied every file git tracks. So now:

  1. SKIP leaves those folders out of the package.
  2. add_our_art() puts our own pictures (packaging/recomp-ui-art/, drawn by
     tools/make_recomp_ui_art.py) where a NES build of recomp-ui looks for its
     three required images: brand_mark.tga, brand_nes.tga and pad_nes.tga.
  3. check_images() refuses the package if it holds any picture that is not
     on the ALLOWED list below, or if our three files aren't ours. A new
     picture in a future nesrecomp or recomp-ui update therefore stops the
     packager until someone has looked at it and added it here.
"""
import os
import shutil

# Leading paths (inside each repository) that never go into the package.
SKIP = {
    "source": ("dist/", "build"),
    "nesrecomp": (".github/", "docs/assets/"),
    "recomp-ui": ("docs/", "assets/consoles/", "assets/common/img/brand_mark.tga"),
}

OUR_ART_DIR = os.path.join("packaging", "recomp-ui-art")    # in this repository
OUR_ART = (                                                  # under recomp-ui/assets/
    "common/img/brand_mark.tga",
    "consoles/nes/img/brand_nes.tga",
    "consoles/nes/img/pad_nes.tga",
)

# Every picture a package may contain, relative to the package folder.
ALLOWED = {
    "source/shadowgreat.png",                                # our icon
    "shadowgreat.png",                                       # the AppImage's copy of it
    "recomp-ui/assets/common/img/caret.tga",                 # recomp-ui's own UI icons
    "recomp-ui/assets/common/img/check_off.tga",
    "recomp-ui/assets/common/img/check_on.tga",
    "recomp-ui/assets/common/img/verdict_bad.tga",
    "recomp-ui/assets/common/img/verdict_none.tga",
    "recomp-ui/assets/common/img/verdict_ok.tga",
    "recomp-ui/assets/common/img/verdict_warn.tga",
    "recomp-ui/assets/common/img/flags.png",                 # Noto Color Emoji flags, OFL-1.1 (NOTICE.md)
}
ALLOWED.update("source/%s/%s" % (OUR_ART_DIR.replace(os.sep, "/"), a) for a in OUR_ART)
ALLOWED.update("recomp-ui/assets/" + a for a in OUR_ART)

IMAGE_NAMES = (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tga", ".webp", ".ico", ".dds",
               ".tif", ".tiff", ".psd", ".svg", ".avif", ".heic", ".ktx", ".pcx")
IMAGE_MAGIC = (b"\x89PNG", b"\xff\xd8\xff", b"GIF8", b"DDS ", b"8BPS", b"II*\x00", b"MM\x00*")


def skip_for(name):
    return SKIP.get(name, ())


def add_our_art(source_root, recomp_ui_out):
    """Copy our pictures into the packaged recomp-ui's assets folder."""
    for rel in OUR_ART:
        src = os.path.join(source_root, OUR_ART_DIR, rel)
        if not os.path.isfile(src):
            raise FileNotFoundError("our art is missing: %s (run tools/make_recomp_ui_art.py)" % src)
        dst = os.path.join(recomp_ui_out, "assets", rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
    return len(OUR_ART)


def _is_image(name, data):
    if name.lower().endswith(IMAGE_NAMES):
        return True
    return data.startswith(IMAGE_MAGIC) or (data[:4] == b"RIFF" and data[8:12] == b"WEBP")


def check_images(package_root, source_root):
    """A list of problems (empty if every picture in the package is allowed)."""
    problems = []
    ours = {}
    for rel in OUR_ART:
        with open(os.path.join(source_root, OUR_ART_DIR, rel), "rb") as f:
            ours["recomp-ui/assets/" + rel] = f.read()
    for base, _, names in os.walk(package_root):
        for name in names:
            path = os.path.join(base, name)
            rel = os.path.relpath(path, package_root).replace(os.sep, "/")
            with open(path, "rb") as f:
                data = f.read()
            if not _is_image(name, data):
                continue
            if rel not in ALLOWED:
                problems.append("%s: a picture that isn't on the allowed list in tools/package_assets.py" % rel)
            elif rel in ours and data != ours[rel]:
                problems.append("%s: should be our own art from %s" % (rel, OUR_ART_DIR))
    for rel in ours:
        if not os.path.isfile(os.path.join(package_root, rel)):
            problems.append("%s: missing (a NES build of recomp-ui needs it)" % rel)
    return problems
