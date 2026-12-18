#!/bin/sh
# Downloads the public Gaia DR4 epoch data and TESS QLP light curves used here into ./odd
ID=5326021891021427840; mkdir -p odd/tess
for t in EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE EPOCH_SPECTRUM_RVS; do
  curl -s -L -o odd/$t.out "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$ID&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=$t&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=votable"
done
for s in 0008 0009 0035 0036 0062 0063 0089 0090; do
  curl -s -L -o odd/tess/qlp_$s.fits "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/qlp/s$s/0000/0003/5566/4290/hlsp_qlp_tess_ffi_s$s-0000000355664290_tess_v01_llc.fits"
done
