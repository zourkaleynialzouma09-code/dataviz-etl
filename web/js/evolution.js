async function initEvolution() {
  const [evolution, variations] = await Promise.all([
    loadJSON('evolution_annuelle.json'),
    loadJSON('station_variations.json')
  ]);

  createChart(
    'chartEvolutionFull',
    'line',
    evolution.map(item => item.annee),
    evolution.map(item => item.trafic),
    'Trafic total'
  );

  createChart(
    'chartVariation',
    'bar',
    evolution.map(item => item.annee),
    evolution.map(item => item.variation_pct),
    'Variation annuelle en %'
  );

  document.getElementById('progressions').innerHTML = variations
    .slice(0, 10)
    .map(station => `
      <tr>
        <td>${station.station}</td>
        <td>${formatNumber(station.trafic_debut)}</td>
        <td>${formatNumber(station.trafic_fin)}</td>
        <td>${station.variation_pct} %</td>
      </tr>
    `)
    .join('');

  document.getElementById('baisses').innerHTML = variations
    .slice(-10)
    .reverse()
    .map(station => `
      <tr>
        <td>${station.station}</td>
        <td>${formatNumber(station.trafic_debut)}</td>
        <td>${formatNumber(station.trafic_fin)}</td>
        <td>${station.variation_pct} %</td>
      </tr>
    `)
    .join('');
}

initEvolution();
