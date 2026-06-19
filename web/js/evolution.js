
async function initEvolution() {
  const [evolution, variations] = await Promise.all([loadJSON('evolution_annuelle.json'), loadJSON('station_variations.json')]);
  createChart('chartEvolutionFull', 'line', evolution.map(x=>x.annee), evolution.map(x=>x.trafic), 'Trafic total');
  createChart('chartVariation', 'bar', evolution.map(x=>x.annee), evolution.map(x=>x.variation_pct), 'Variation annuelle en %');
  document.getElementById('progressions').innerHTML = variations.slice(0, 10).map(x=>`<tr><td>${x.station}</td><td>${formatNumber(x.trafic_debut)}</td><td>${formatNumber(x.trafic_fin)}</td><td>${x.variation_pct} %</td></tr>`).join('');
  document.getElementById('baisses').innerHTML = variations.slice(-10).reverse().map(x=>`<tr><td>${x.station}</td><td>${formatNumber(x.trafic_debut)}</td><td>${formatNumber(x.trafic_fin)}</td><td>${x.variation_pct} %</td></tr>`).join('');
}
initEvolution();
