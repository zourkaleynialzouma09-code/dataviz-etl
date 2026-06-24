async function initDashboard() {
  const [kpis, evolution, topStations, repartition] = await Promise.all([
    loadJSON('kpis.json'),
    loadJSON('evolution_annuelle.json'),
    loadJSON('top_stations.json'),
    loadJSON('repartition_reseau.json')
  ]);

  document.getElementById('kpi-year').textContent = kpis.annee_reference;
  document.getElementById('kpi-stations').textContent = formatNumber(kpis.nb_stations);
  document.getElementById('kpi-trafic').textContent = formatNumber(kpis.trafic_total);
  document.getElementById('kpi-var').textContent = `${kpis.variation_vs_annee_precedente} %`;

  createChart(
    'chartEvolution',
    'line',
    evolution.map(item => item.annee),
    evolution.map(item => item.trafic),
    'Trafic annuel'
  );

  createChart(
    'chartTop',
    'bar',
    topStations.map(item => item.station),
    topStations.map(item => item.trafic),
    'Top stations'
  );

  createChart(
    'chartReseau',
    'doughnut',
    repartition.map(item => item.reseau),
    repartition.map(item => item.trafic),
    'Répartition par réseau'
  );
}

initDashboard();
