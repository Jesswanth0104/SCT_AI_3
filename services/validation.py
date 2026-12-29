
from pathlib import Path
from PIL import Image, ImageStat, ImageFilter
from PIL import Image, ImageStat, UnidentifiedImageError


MIN_WIDTH = 300
MIN_HEIGHT = 300
BLUR_THRESHOLD = 15
BLANK_STD_THRESHOLD = 8


def validate_document_image(image_path: str) -> dict:
    """
    Checks whether an uploaded document image is suitable
    for AI-based extraction.
    """

    path = Path(image_path)

    if not path.exists():
        return {
            "valid": False,
            "issues": ["Image file does not exist."]
        }

    try:
        image = Image.open(path)
        image.verify()

        # Reopen after verify because verify() invalidates the image object.
        image = Image.open(path).convert("L")

    except (UnidentifiedImageError, OSError, ValueError):
        return {
            "valid": False,
            "issues": ["Invalid or corrupted image file."]
        }

    width, height = image.size
    issues = []

    # Resolution check
    if width < MIN_WIDTH or height < MIN_HEIGHT:
        issues.append(
            f"Low resolution: {width}x{height}. "
            f"Minimum recommended size is {MIN_WIDTH}x{MIN_HEIGHT}."
        )

    # Blank or nearly blank image check
    statistics = ImageStat.Stat(image)
    standard_deviation = statistics.stddev[0]

    if standard_deviation < BLANK_STD_THRESHOLD:
        issues.append(
            "Image appears blank or contains very little visual information."
        )

    # Blur detection using edge variation
    edges = image.filter(ImageFilter.FIND_EDGES)
    edge_statistics = ImageStat.Stat(edges)
    edge_variation = edge_statistics.stddev[0]

    if edge_variation < BLUR_THRESHOLD:
        issues.append(
            "Image may be blurry or lack sufficient detail."
        )

    return {
        "valid": len(issues) == 0,
        "image_width": width,
        "image_height": height,
        "issues": issues
    }
