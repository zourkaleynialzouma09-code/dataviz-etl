
async function loadJSON(fileName) {
  const response = await fetch(`data/${fileName}`);
  if (!response.ok) throw new Error(`Impossible de charger ${fileName}`);
  return response.json();
}

function formatNumber(value) {
  return new Intl.NumberFormat('fr-FR').format(value);
}

function createChart(canvasId, type, labels, values, label) {
  const ctx = document.getElementById(canvasId);
  return new Chart(ctx, {
    type,
    data: { labels, datasets: [{ label, data: values, borderWidth: 2, tension: .35 }] },
    options: { responsive: true, plugins: { legend: { labels: { color: '#e5e7eb' } } }, scales: { x: { ticks: { color: '#cbd5e1' }, grid: { color: '#334155' } }, y: { ticks: { color: '#cbd5e1' }, grid: { color: '#334155' } } } }
  });
}
