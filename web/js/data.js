async function loadJSON(fileName) {
  const response = await fetch(`data/${fileName}`);

  if (!response.ok) {
    throw new Error(`Impossible de charger le fichier ${fileName}`);
  }

  return response.json();
}

function formatNumber(value) {
  return new Intl.NumberFormat('fr-FR').format(value);
}

function createChart(canvasId, type, labels, values, label) {
  const canvas = document.getElementById(canvasId);

  return new Chart(canvas, {
    type: type,
    data: {
      labels: labels,
      datasets: [{
        label: label,
        data: values,
        borderWidth: 2,
        tension: 0.35
      }]
    },
    options: {
      responsive: true,
      plugins: {
        legend: {
          labels: {
            color: '#e5e7eb'
          }
        }
      },
      scales: type === 'doughnut' ? {} : {
        x: {
          ticks: { color: '#cbd5e1' },
          grid: { color: '#334155' }
        },
        y: {
          ticks: { color: '#cbd5e1' },
          grid: { color: '#334155' }
        }
      }
    }
  });
}
