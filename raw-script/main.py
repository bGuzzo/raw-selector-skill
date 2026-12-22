import logging
import multiprocessing
import os
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

from tqdm import tqdm

from util import find_raws, make_preview, remove_preview

LOGGER: logging.Logger = logging.getLogger("raw-preview")
MAX_WORKERS: int = (os.cpu_count() or 8) * 6


def main() -> None:
    """Start one preview task per photo and show a tqdm bar of finished tasks."""
    if len(sys.argv) != 2:
        raise SystemExit("Usage: uv run main.py <folder>")

    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)s %(filename)s:%(lineno)d %(message)s"
    )
    folder: Path = Path(sys.argv[1]).expanduser().resolve()
    raws: list[Path] = find_raws(folder)
    preview_dir: Path = folder / "preview"
    preview_dir.mkdir()
    pool = ProcessPoolExecutor(
        max_workers=MAX_WORKERS, mp_context=multiprocessing.get_context("spawn")
    )

    try:
        futures = [pool.submit(make_preview, raw, preview_dir) for raw in raws]
        LOGGER.info(f"Found {len(futures)} in folder {folder}.")
        for future in tqdm(as_completed(futures), total=len(raws), desc="Previews", unit="photo"):
            future.result()
        pool.shutdown(wait=True)
    except BaseException:
        pool.shutdown(wait=True, cancel_futures=True)
        LOGGER.exception(
            "Preview generation failed. Removed the partial preview folder %s.", preview_dir
        )
        remove_preview(preview_dir)
        raise

    LOGGER.info("Created %d previews in %s.", len(raws), preview_dir)


if __name__ == "__main__":
    main()
