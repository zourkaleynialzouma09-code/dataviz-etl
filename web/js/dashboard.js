
async function initDashboard() {
  const [kpis, evolution, top, repartition] = await Promise.all([
    loadJSON('kpis.json'), loadJSON('evolution_annuelle.json'), loadJSON('top_stations.json'), loadJSON('repartition_reseau.json')
  ]);
  document.getElementById('kpi-year').textContent = kpis.annee_reference;
  document.getElementById('kpi-stations').textContent = formatNumber(kpis.nb_stations);
  document.getElementById('kpi-trafic').textContent = formatNumber(kpis.trafic_total);
  document.getElementById('kpi-var').textContent = `${kpis.variation_vs_annee_precedente} %`;
  createChart('chartEvolution', 'line', evolution.map(x=>x.annee), evolution.map(x=>x.trafic), 'Trafic annuel');
  createChart('chartTop', 'bar', top.map(x=>x.station), top.map(x=>x.trafic), 'Top stations');
  createChart('chartReseau', 'doughnut', repartition.map(x=>x.reseau), repartition.map(x=>x.trafic), 'Répartition par réseau');
}
initDashboard();
