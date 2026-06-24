let stations = [];

function renderTable(data) {
  const tbody = document.getElementById('stations-body');

  tbody.innerHTML = data
    .slice(0, 80)
    .map(row => `
      <tr>
        <td>${row.annee}</td>
        <td>${row.station}</td>
        <td>${row.reseau}</td>
        <td>${row.ville}</td>
        <td>${formatNumber(row.trafic)}</td>
      </tr>
    `)
    .join('');
}

function applyFilters() {
  const search = document.getElementById('search').value.toLowerCase();
  const selectedYear = document.getElementById('year-filter').value;

  const filteredStations = stations.filter(station => {
    const matchYear = selectedYear === 'all' || String(station.annee) === selectedYear;
    const matchSearch =
      station.station.toLowerCase().includes(search) ||
      station.ville.toLowerCase().includes(search) ||
      station.reseau.toLowerCase().includes(search);

    return matchYear && matchSearch;
  });

  renderTable(filteredStations);
}

async function initStations() {
  stations = await loadJSON('historique_stations.json');

  const years = [...new Set(stations.map(station => station.annee))].sort();
  const yearFilter = document.getElementById('year-filter');

  yearFilter.innerHTML = '<option value="all">Toutes les années</option>';
  yearFilter.innerHTML += years.map(year => `<option value="${year}">${year}</option>`).join('');

  document.getElementById('search').addEventListener('input', applyFilters);
  yearFilter.addEventListener('change', applyFilters);

  applyFilters();
}

initStations();
