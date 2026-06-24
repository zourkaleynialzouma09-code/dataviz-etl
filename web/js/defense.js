async function initDefense() {
  const [mois, typeJour, periodes] = await Promise.all([
    loadJSON('defense_mois.json'),
    loadJSON('defense_type_jour.json'),
    loadJSON('defense_avant_apres.json')
  ]);

  createChart(
    'chartDefenseMois',
    'line',
    mois.map(item => item.mois_libelle),
    mois.map(item => item.total),
    'Fréquentation moyenne mensuelle'
  );

  createChart(
    'chartTypeJour',
    'bar',
    typeJour.map(item => item.type_jour),
    typeJour.map(item => item.total),
    'Moyenne par type de jour'
  );

  createChart(
    'chartAvantApres',
    'bar',
    periodes.map(item => item.periode),
    periodes.map(item => item.total),
    'Avant / depuis 2020'
  );
}

initDefense();
