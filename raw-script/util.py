import io
import os
import shutil
import sys
from pathlib import Path

if sys._is_gil_enabled() or os.environ.get("PYTHON_GIL") != "0":
    os.execve(
        sys.executable,
        [sys.executable, "-X", "gil=0", *sys.argv],
        {**os.environ, "PYTHON_GIL": "0"},
    )

import rawpy
from PIL import Image, ImageOps

OUTPUT_DIRS: tuple[str, ...] = ("preview", "selected", "discarded")
MAX_EDGE: int = 1024
JPEG_QUALITY: int = 90


def make_preview(source: Path, preview_dir: Path) -> None:
    if sys._is_gil_enabled():
        raise RuntimeError("The GIL must stay disabled in preview workers.")

    with rawpy.imread(str(source)) as raw:
        try:
            thumb = raw.extract_thumb()
            if isinstance(thumb.data, bytes):
                image = ImageOps.exif_transpose(Image.open(io.BytesIO(thumb.data)))
            else:
                image = Image.fromarray(thumb.data)
        except rawpy.LibRawNoThumbnailError, rawpy.LibRawUnsupportedThumbnailError, OSError:
            image = Image.fromarray(raw.postprocess(half_size=True, use_camera_wb=True))

    image = image.convert("RGB")
    image.thumbnail((MAX_EDGE, MAX_EDGE), Image.Resampling.LANCZOS)
    image.save(preview_dir / f"{source.name}.jpg", "JPEG", quality=JPEG_QUALITY, optimize=True)


def find_raws(folder: Path) -> list[Path]:
    if not folder.is_dir():
        raise NotADirectoryError(folder)

    for name in OUTPUT_DIRS:
        if (folder / name).exists():
            raise FileExistsError(folder / name)

    raws: list[Path] = sorted(
        path
        for path in folder.iterdir()
        if path.is_file()
        and not path.is_symlink()
        and not path.name.startswith(".")
        and path.suffix.lower() == ".arw"
    )
    if not raws:
        raise ValueError(f"No ARW files in {folder}")

    return raws


def remove_preview(preview_dir: Path) -> None:
    shutil.rmtree(preview_dir, ignore_errors=True)
