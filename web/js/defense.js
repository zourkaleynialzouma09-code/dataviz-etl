
async function initDefense() {
  const [mois, typeJour, periodes] = await Promise.all([loadJSON('defense_mois.json'), loadJSON('defense_type_jour.json'), loadJSON('defense_avant_apres.json')]);
  createChart('chartDefenseMois', 'line', mois.map(x=>x.mois_libelle), mois.map(x=>x.total), 'Fréquentation moyenne mensuelle');
  createChart('chartTypeJour', 'bar', typeJour.map(x=>x.type_jour), typeJour.map(x=>x.total), 'Moyenne par type de jour');
  createChart('chartAvantApres', 'bar', periodes.map(x=>x.periode), periodes.map(x=>x.total), 'Avant / depuis 2020');
}
initDefense();
