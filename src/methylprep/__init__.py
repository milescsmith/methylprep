# Lib
import warnings
from logging import NullHandler, getLogger

warnings.simplefilter(action="ignore", category=FutureWarning)
# App
from .download import build_composite_dataset, convert_miniml, run_series, run_series_list
from .files import Manifest, get_sample_sheet, get_sample_sheet_s3  # pyright: ignore[reportUnknownVariableType]
from .models import ArrayType, parse_sample_sheet_into_idat_datasets
from .processing import consolidate_values_for_sheet, make_pipeline, run_pipeline

getLogger(__name__).addHandler(NullHandler())

#import numpy as np
#np.seterr(all='raise') -- for debugging overflow / underflow somewhere

__all__ = [
    "ArrayType",
    "Manifest",
    "build_composite_dataset",
    "consolidate_values_for_sheet",
    "convert_miniml",
    #'get_manifest',
    #'get_raw_datasets',
    "get_sample_sheet",
    "make_pipeline",
    "parse_sample_sheet_into_idat_datasets",
    "run_pipeline",
    "run_series",
    "run_series_list",
]
