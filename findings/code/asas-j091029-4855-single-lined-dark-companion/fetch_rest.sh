eval "$(grep -E '^(C|W)=' fetch.sh)"
for k in $(seq 1 120); do n=$(printf %03d $k); [ -s chunks/t_$n.csv ] && continue
 ls chunks/t_$n[a-h].csv >/dev/null 2>&1 && [ $(ls chunks/t_$n[a-h].csv | wc -l) = 8 ] && continue
 python -c "
T=12*2**59; k=$k-1; a=T*k//120; b=T*(k+1)//120
for q in range(8): print('$n'+'abcdefgh'[q], a+(b-a)*q//8, a+(b-a)*(q+1)//8-1)" | tr -d '\r'
done > rest.txt
wc -l rest.txt
for try in 1 2 3 4; do miss=0
 while read n a b; do f=chunks/t_$n.csv; [ -s $f ] && continue
  python tap_async.py $f "SELECT $C FROM gaiadr4.gaia_source WHERE source_id BETWEEN $a AND $b AND parallax > 5 AND $W" </dev/null | grep -E '^phase' | sed "s/^/$n /"
  [ -s $f ] || miss=1
 done < rest.txt; [ $miss = 0 ] && break
done
exp=$(tail -n +2 count.csv | tr -d '\r' | awk -F, '{s+=$2}END{print s}'); tot=$(cat chunks/t_*.csv | grep -vc '^source_id')
echo "rows $tot expected $exp"; wc -l chunks/t_*.csv | grep -v total | awk '$1>=50001{print "CAPPED",$2}'
[ "$tot" = "$exp" ]
