C="source_id, ra, dec, parallax, parallax_error, pmra, pmra_error, pmdec, pmdec_error, phot_g_mean_mag, phot_g_mean_flux, phot_bp_mean_flux, phot_rp_mean_flux, phot_bp_mean_flux_over_error, phot_rp_mean_flux_over_error, bp_rp, ruwe, ipd_frac_multi_peak, ipd_frac_odd_win, radial_velocity, radial_velocity_error, ag, ebpminrp, teff, mh, unreliable_astrometry, unreliable_g_photometry, colour_origin"
W="parallax_over_error > 20 AND phot_g_mean_mag < 18 AND bp_rp IS NOT NULL"
python -c "
N=120; T=12*2**59
for k in range(N): print(T*k//N, T*(k+1)//N-1)" | tr -d '\r' > s.txt
get(){ f=chunks/t_$1.csv; [ -s $f ] || python tap_async.py $f "SELECT $C FROM gaiadr4.gaia_source WHERE source_id BETWEEN $2 AND $3 AND parallax > 5 AND $W" </dev/null | grep -E '^(phase|saved)' | sed "s/^/$1 /"; }
for try in $(seq 1 12); do i=0
 while read a b; do i=$((i+1)); get $(printf %03d $i) $a $b &
  while [ $(jobs -rp | wc -l) -ge 3 ]; do sleep 1; done
 done < s.txt; wait
 [ $(ls chunks/t_*.csv | wc -l) = 120 ] && break; sleep 20
done
exp=$(tail -n +2 count.csv | tr -d '\r' | awk -F, '{s+=$2}END{print s}')
tot=$(cat chunks/t_*.csv | grep -vc '^source_id')
echo "chunks $(ls chunks/t_*.csv | wc -l)/120 rows $tot expected $exp largest $(wc -l chunks/t_*.csv | grep -v total | sort -n | tail -1)"
[ "$tot" = "$exp" ]
[ -z "$(wc -l chunks/t_*.csv | grep -v total | awk '$1>=50001')" ] || echo CAPPED
