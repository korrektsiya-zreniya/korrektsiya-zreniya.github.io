document.addEventListener('DOMContentLoaded', function() {
    var form = document.getElementById('simple-calc-form');
    if (!form) return;

    // Elements
    var sphEl = document.getElementById('sc-sph');
    var cylEl = document.getElementById('sc-cyl');
    var axisEl = document.getElementById('sc-axis');
    var pachEl = document.getElementById('sc-pach');
    var ageEl = document.getElementById('sc-age');
    // Fixed constants
    var OZ = 6.5; // mm
    var PLATFORM_MULT = 1.15;
    var FLAP_VALUES = { lasik: 100, smile: 120, prk: 50 };

    // Method result elements
    var methods = ['lasik', 'smile', 'prk'];

    function getMethodEls(method) {
        return {
            ad: document.getElementById('sc-ad-' + method),
            flap: document.getElementById('sc-flap-' + method),
            rsb: document.getElementById('sc-rsb-' + method),
            pta: document.getElementById('sc-pta-' + method),
            score: document.getElementById('sc-score-' + method),
            verdict: document.getElementById('sc-verdict-' + method)
        };
    }

    // Bind inputs
    var allInputs = form.querySelectorAll('input');
    for (var i = 0; i < allInputs.length; i++) {
        allInputs[i].addEventListener('input', recalc);
        allInputs[i].addEventListener('change', recalc);
    }

    // Lock axis when cyl=0
    function updateAxisLock() {
        var cyl = parseFloat(cylEl.value) || 0;
        if (Math.abs(cyl) < 0.25) {
            axisEl.disabled = true;
            axisEl.style.opacity = '0.4';
        } else {
            axisEl.disabled = false;
            axisEl.style.opacity = '1';
        }
    }
    cylEl.addEventListener('input', updateAxisLock);
    cylEl.addEventListener('change', updateAxisLock);

    function recalc() {
        updateAxisLock();

        var sph = parseFloat(sphEl.value) || 0;
        var cyl = parseFloat(cylEl.value) || 0;
        var axis = parseFloat(axisEl.value) || 0;
        var pach = parseFloat(pachEl.value) || 0;
        var age = parseInt(ageEl.value) || 0;

        // Ablation depth (same for all methods — only tissue removal by laser)
        var powerAtAxis = Math.abs(sph);
        var powerPerpAxis = Math.abs(sph + cyl);
        var maxPower = Math.max(powerAtAxis, powerPerpAxis);
        var ad = (Math.pow(OZ, 2) * maxPower) / 3;
        ad = ad * PLATFORM_MULT;

        var adText = '-';
        if (ad > 0) {
            if (Math.abs(cyl) > 0.25) {
                var minPower = Math.min(powerAtAxis, powerPerpAxis);
                var minAd = ((Math.pow(OZ, 2) * minPower) / 3) * PLATFORM_MULT;
                adText = minAd.toFixed(1) + '–' + ad.toFixed(1) + ' мкм';
            } else {
                adText = ad.toFixed(1) + ' мкм';
            }
        }

        // MRSE
        var mrse = sph + (cyl / 2);

        // Calculate for each method
        for (var m = 0; m < methods.length; m++) {
            var method = methods[m];
            var els = getMethodEls(method);
            var flap = FLAP_VALUES[method];

            els.ad.innerText = adText;
            els.flap.innerText = flap + ' мкм';

            if (ad === 0 || pach === 0) {
                els.rsb.innerText = '-';
                els.pta.innerText = '-';
                els.score.innerText = '-';
                els.verdict.innerHTML = '-';
                continue;
            }

            // RSB
            var rsb = pach - flap - ad;
            els.rsb.innerText = rsb.toFixed(0) + ' мкм';
            els.rsb.style.color = rsb >= 300 ? '#2e7d32' : rsb >= 280 ? '#e65100' : '#c62828';
            els.rsb.style.fontWeight = 'bold';

            // PTA
            var pta = ((flap + ad) / pach) * 100;
            els.pta.innerText = pta.toFixed(1) + '%';
            els.pta.style.color = pta < 40 ? '#2e7d32' : pta <= 45 ? '#e65100' : '#c62828';
            els.pta.style.fontWeight = 'bold';

            // Score (Randleman)
            var score = 0;
            // topo=0 (assumed normal)
            // RSB
            if (rsb > 300) score += 0;
            else if (rsb >= 280) score += 1;
            else if (rsb >= 260) score += 2;
            else if (rsb >= 240) score += 3;
            else score += 4;
            // Age
            if (age >= 30) score += 0;
            else if (age >= 26) score += 1;
            else if (age >= 22) score += 2;
            else if (age >= 18) score += 3;
            else score += 4;
            // Pachymetry
            if (pach > 510) score += 0;
            else if (pach >= 496) score += 1;
            else if (pach >= 481) score += 2;
            else if (pach >= 466) score += 3;
            else score += 4;
            // MRSE
            if (mrse > -8) score += 0;
            else if (mrse >= -10) score += 1;
            else if (mrse >= -12) score += 2;
            else if (mrse >= -14) score += 3;
            else score += 4;

            els.score.innerText = score;

            // Verdict
            var verdict = '';
            if (rsb < 250) {
                verdict = '<span style="color:#c62828; font-weight:bold;">⛔ Противопоказано</span>';
            } else if (score <= 2) {
                if (pta > 40) {
                    verdict = '<span style="color:#e65100; font-weight:bold;">⚠️ Опасно (PTA>' + pta.toFixed(0) + '%)</span>';
                } else {
                    verdict = '<span style="color:#2e7d32; font-weight:bold;">✅ Допустимо</span>';
                }
            } else if (score === 3) {
                verdict = '<span style="color:#e65100; font-weight:bold;">⚠️ Сомнительно</span>';
            } else {
                verdict = '<span style="color:#c62828; font-weight:bold;">⛔ Противопоказано</span>';
            }
            els.verdict.innerHTML = verdict;
        }
    }

    // Initial
    updateAxisLock();
    recalc();
});
