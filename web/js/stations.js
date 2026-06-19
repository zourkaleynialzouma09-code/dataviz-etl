
let stations = [];
function renderTable(data) {
  const tbody = document.getElementById('stations-body');
  tbody.innerHTML = data.slice(0, 80).map(row => `<tr><td>${row.annee}</td><td>${row.station}</td><td>${row.reseau}</td><td>${row.ville}</td><td>${formatNumber(row.trafic)}</td></tr>`).join('');
}
async function initStations() {
  stations = await loadJSON('historique_stations.json');
  const years = [...new Set(stations.map(x => x.annee))].sort();
  document.getElementById('year-filter').innerHTML = '<option value="all">Toutes les années</option>' + years.map(y => `<option>${y}</option>`).join('');
  applyFilters();
}
function applyFilters() {
  const q = document.getElementById('search').value.toLowerCase();
  const y = document.getElementById('year-filter').value;
  const filtered = stations.filter(s => (y === 'all' || String(s.annee) === y) && (s.station.toLowerCase().includes(q) || s.ville.toLowerCase().includes(q) || s.reseau.toLowerCase().includes(q)));
  renderTable(filtered);
}
document.getElementById('search').addEventListener('input', applyFilters);
document.getElementById('year-filter').addEventListener('change', applyFilters);
initStations();
