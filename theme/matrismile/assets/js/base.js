/* Matrismile : interactions communes aux 6 propositions (sans bibliothèque). */
(function () {
	'use strict';
	var doc = document.documentElement;
	var calme = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
	doc.classList.add('js');

	/* En-tête : se réduit au défilement */
	var entete = document.querySelector('[data-entete]');
	if (entete) {
		var maj = function () { entete.classList.toggle('est-reduit', window.scrollY > 40); };
		maj();
		window.addEventListener('scroll', maj, { passive: true });
	}

	/* Bandeau d'information fermable (mémorisé pour la session) */
	var bandeau = document.querySelector('[data-bandeau]');
	if (bandeau) {
		try { if (sessionStorage.getItem('mx-bandeau') === 'ferme') { bandeau.hidden = true; } } catch (e) {}
		bandeau.querySelector('button').addEventListener('click', function () {
			bandeau.hidden = true;
			try { sessionStorage.setItem('mx-bandeau', 'ferme'); } catch (e) {}
		});
	}

	/* Menu mobile */
	var burger = document.querySelector('[data-burger]');
	var menu = document.querySelector('[data-menu]');
	if (burger && menu) {
		burger.addEventListener('click', function () {
			var ouvert = burger.getAttribute('aria-expanded') === 'true';
			burger.setAttribute('aria-expanded', String(!ouvert));
			burger.setAttribute('aria-label', ouvert ? 'Ouvrir le menu' : 'Fermer le menu');
			doc.classList.toggle('menu-ouvert', !ouvert);
		});
		document.addEventListener('keydown', function (e) {
			if (e.key === 'Escape' && doc.classList.contains('menu-ouvert')) { burger.click(); burger.focus(); }
		});
	}
	document.querySelectorAll('.menu__deplier').forEach(function (b) {
		b.addEventListener('click', function () {
			var ouvert = b.getAttribute('aria-expanded') === 'true';
			b.setAttribute('aria-expanded', String(!ouvert));
			b.parentElement.classList.toggle('est-ouvert', !ouvert);
		});
	});

	/* Copier l'adresse e-mail */
	document.querySelectorAll('[data-copier]').forEach(function (b) {
		b.addEventListener('click', function () {
			var texte = b.getAttribute('data-copier');
			var fini = function () {
				var avant = b.getAttribute('data-libelle') || b.textContent;
				b.setAttribute('data-libelle', avant);
				b.classList.add('est-copie');
				b.querySelector('span').textContent = 'Adresse copiée';
				setTimeout(function () { b.classList.remove('est-copie'); b.querySelector('span').textContent = 'Copier l’adresse e-mail'; }, 2200);
			};
			if (navigator.clipboard) { navigator.clipboard.writeText(texte).then(fini, fini); } else { fini(); }
		});
	});

	/* Apparition au défilement */
	var aVoir = document.querySelectorAll('[data-apparition], .apparition');
	if ('IntersectionObserver' in window && !calme) {
		var io = new IntersectionObserver(function (entrees) {
			entrees.forEach(function (en) {
				if (en.isIntersecting) { en.target.classList.add('est-visible'); io.unobserve(en.target); }
			});
		}, { rootMargin: '0px 0px -12% 0px' });
		aVoir.forEach(function (el) { io.observe(el); });
	} else {
		aVoir.forEach(function (el) { el.classList.add('est-visible'); });
	}

	/* Compteurs (chiffres factuels) */
	var compteurs = document.querySelectorAll('.compteur');
	if (compteurs.length && 'IntersectionObserver' in window && !calme) {
		var ioc = new IntersectionObserver(function (entrees) {
			entrees.forEach(function (en) {
				if (!en.isIntersecting) { return; }
				ioc.unobserve(en.target);
				var el = en.target, fin = parseInt(el.textContent, 10), t0 = null;
				if (isNaN(fin)) { return; }
				var pas = function (t) {
					if (!t0) { t0 = t; }
					var k = Math.min((t - t0) / 900, 1);
					el.textContent = String(Math.round(fin * (1 - Math.pow(1 - k, 3))));
					if (k < 1) { requestAnimationFrame(pas); }
				};
				el.textContent = '0';
				requestAnimationFrame(pas);
			});
		}, { threshold: 0.6 });
		compteurs.forEach(function (c) { ioc.observe(c); });
	}

	/* Parcours : l'étape au centre de l'écran devient active ; dans un parcours
	   « interactif » (proposition 4), on active aussi au survol, au clic, au clavier,
	   et les étapes défilent seules tant que la section est visible. */
	document.querySelectorAll('.parcours').forEach(function (conteneur) {
		var etapes = conteneur.querySelectorAll('.parcours__etape');
		if (!etapes.length) { return; }
		var interactif = conteneur.classList.contains('p4-equip') || conteneur.classList.contains('parcours--interactif');
		var jauges = conteneur.querySelector('.p4-equip__compteur, .parcours__jauges');
		var actif = 1, minuteur = null, survol = false, visible = false;
		if (jauges) { etapes.forEach(function () { jauges.appendChild(document.createElement('i')); }); }
		function activer(n) {
			actif = n;
			etapes.forEach(function (e, i) { e.classList.toggle('est-active', i === n - 1); });
			conteneur.setAttribute('data-actif', String(n));
			if (jauges) {
				jauges.querySelectorAll('i').forEach(function (j, i) {
					j.classList.remove('est-actif'); void j.offsetWidth; j.classList.toggle('est-actif', i === n - 1);
				});
			}
		}
		function relancer() {
			clearTimeout(minuteur);
			if (!interactif || calme || survol || !visible) { conteneur.classList.add('en-pause'); return; }
			conteneur.classList.remove('en-pause');
			minuteur = setTimeout(function () { activer(actif % etapes.length + 1); relancer(); }, 5000);
		}
		etapes.forEach(function (e, i) {
			e.setAttribute('data-etape', String(i + 1));
			if (!interactif) { return; }
			e.setAttribute('tabindex', '0');
			e.setAttribute('role', 'button');
			e.addEventListener('mouseenter', function () { survol = true; activer(i + 1); relancer(); });
			e.addEventListener('mouseleave', function () { survol = false; relancer(); });
			e.addEventListener('click', function () { activer(i + 1); relancer(); });
			e.addEventListener('focus', function () { activer(i + 1); relancer(); });
			e.addEventListener('keydown', function (ev) {
				if (ev.key === 'ArrowDown' || ev.key === 'ArrowRight') { ev.preventDefault(); etapes[(i + 1) % etapes.length].focus(); }
				if (ev.key === 'ArrowUp' || ev.key === 'ArrowLeft') { ev.preventDefault(); etapes[(i - 1 + etapes.length) % etapes.length].focus(); }
			});
		});
		activer(1);
		if (!('IntersectionObserver' in window)) { return; }
		if (interactif) {
			new IntersectionObserver(function (entrees) { visible = entrees[0].isIntersecting; relancer(); }, { threshold: 0.35 }).observe(conteneur);
		} else {
			var ioe = new IntersectionObserver(function (entrees) {
				entrees.forEach(function (en) { if (en.isIntersecting) { activer(Number(en.target.getAttribute('data-etape'))); } });
			}, { rootMargin: '-45% 0px -45% 0px' });
			etapes.forEach(function (e) { ioe.observe(e); });
		}
	});

	/* Proposition 1 : l'aperçu photo d'un soin suit le curseur horizontalement */
	document.querySelectorAll('.p1-soin').forEach(function (ligne) {
		ligne.addEventListener('mousemove', function (ev) {
			var r = ligne.getBoundingClientRect();
			ligne.style.setProperty('--x', Math.max(15, Math.min(85, (ev.clientX - r.left) / r.width * 100)) + '%');
		});
	});

	/* Onglets construits à partir des blocs (chaque panneau reste un bloc éditable) */
	document.querySelectorAll('.onglets').forEach(function (zone, z) {
		var panneaux = zone.querySelectorAll(':scope > .onglets__panneau, :scope > .wp-block-group__inner-container > .onglets__panneau');
		if (!panneaux.length) { return; }
		var barre = document.createElement('div');
		barre.className = 'onglets__barre';
		barre.setAttribute('role', 'tablist');
		panneaux.forEach(function (pan, i) {
			var titre = pan.querySelector('h3');
			var id = 'onglet-' + z + '-' + i;
			pan.id = pan.id || id + '-panneau';
			pan.setAttribute('role', 'tabpanel');
			pan.setAttribute('aria-labelledby', id);
			var b = document.createElement('button');
			b.type = 'button';
			b.id = id;
			b.className = 'onglets__bouton';
			b.setAttribute('role', 'tab');
			b.setAttribute('aria-controls', pan.id);
			var ic = pan.querySelector('.onglets__ico');
			b.innerHTML = (ic ? ic.innerHTML : '') + '<span>' + (titre ? titre.textContent : 'Onglet ' + (i + 1)) + '</span>';
			b.addEventListener('click', function () { choisir(i); });
			b.addEventListener('keydown', function (e) {
				if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
					var n = (i + (e.key === 'ArrowRight' ? 1 : -1) + panneaux.length) % panneaux.length;
					choisir(n); barre.children[n].focus();
				}
			});
			barre.appendChild(b);
		});
		function choisir(n) {
			panneaux.forEach(function (pan, i) {
				var actif = i === n;
				pan.hidden = !actif;
				barre.children[i].setAttribute('aria-selected', String(actif));
				barre.children[i].tabIndex = actif ? 0 : -1;
			});
		}
		zone.insertBefore(barre, panneaux[0]);
		zone.classList.add('onglets--actifs');
		choisir(0);
	});

	/* Défilement horizontal piloté par boutons */
	document.querySelectorAll('[data-defilement], .defilement').forEach(function (zone) {
		var piste = zone.querySelector('.defilement__piste');
		zone.querySelectorAll('[data-sens]').forEach(function (b) {
			b.addEventListener('click', function () {
				piste.scrollBy({ left: (b.getAttribute('data-sens') === 'suivant' ? 1 : -1) * piste.clientWidth * 0.8, behavior: calme ? 'auto' : 'smooth' });
			});
		});
	});

	/* Horaires : le jour en cours est surligné */
	var jours = document.querySelectorAll('[data-jour]');
	if (jours.length) {
		var aujourdhui = new Date().getDay();
		jours.forEach(function (j) { if (parseInt(j.getAttribute('data-jour'), 10) === aujourdhui) { j.classList.add('est-aujourdhui'); } });
	}

	/* Proposition 5 : cartes flottantes du héros qui suivent légèrement la souris */
	document.querySelectorAll('[data-parallaxe]').forEach(function (zone) {
		if (calme || !window.matchMedia('(hover: hover)').matches) { return; }
		var cartes = zone.querySelectorAll('[data-profondeur]');
		var hote = zone.closest('section') || zone;
		hote.addEventListener('mousemove', function (ev) {
			var r = hote.getBoundingClientRect();
			var x = (ev.clientX - r.left) / r.width - 0.5, y = (ev.clientY - r.top) / r.height - 0.5;
			cartes.forEach(function (c) {
				var k = parseFloat(c.getAttribute('data-profondeur')) || 10;
				c.style.translate = (x * k).toFixed(1) + 'px ' + (y * k).toFixed(1) + 'px';
			});
		});
		hote.addEventListener('mouseleave', function () { cartes.forEach(function (c) { c.style.translate = ''; }); });
	});

	/* Propositions 2, 3, 5, 6, 7 : la fiche du praticien à la une change au survol ou au clic d'une vignette */
	document.querySelectorAll('.p5-equipe, .equipe-une').forEach(function (zone) {
		var vignettes = zone.querySelectorAll('.p5-vignette, .equipe-une__vignette');
		var fiches = zone.querySelectorAll('.p5-fiche, .equipe-une__fiche');
		function montrer(n) {
			fiches.forEach(function (f) { f.hidden = f.getAttribute('data-fiche') !== n; });
			vignettes.forEach(function (v) { v.setAttribute('aria-pressed', String(v.getAttribute('data-fiche') === n)); });
		}
		vignettes.forEach(function (v) {
			var n = v.getAttribute('data-fiche');
			v.addEventListener('click', function () { montrer(n); });
			v.addEventListener('mouseenter', function () { montrer(n); });
			v.addEventListener('focus', function () { montrer(n); });
		});
		montrer('0');
	});

	/* Proposition 5 : volets des équipements, ouverts au survol, au clic ou au clavier */
	document.querySelectorAll('[data-volets]').forEach(function (zone) {
		var volets = zone.querySelectorAll('.p5-volet');
		function ouvrir(v) { volets.forEach(function (x) { x.classList.toggle('est-ouvert', x === v); }); }
		volets.forEach(function (v) {
			v.addEventListener('mouseenter', function () { ouvrir(v); });
			v.addEventListener('click', function () { ouvrir(v); });
			v.addEventListener('focus', function () { ouvrir(v); });
		});
	});

	/* Proposition 6 : diaporama du héros (fondu lent, barres de progression, pause hors écran) */
	document.querySelectorAll('[data-diapo]').forEach(function (zone) {
		var vues = zone.querySelectorAll('.p6-diapo__vue');
		var boutons = zone.querySelectorAll('.p6-diapo__nav button');
		var n = 0, minuteur = null, visible = true;
		function montrer(i) {
			n = i;
			vues.forEach(function (v, k) { v.classList.toggle('est-active', k === i); });
			boutons.forEach(function (b, k) {
				b.setAttribute('aria-current', String(k === i));
				b.classList.remove('est-actif'); void b.offsetWidth; b.classList.toggle('est-actif', k === i);
			});
		}
		function relancer() {
			clearTimeout(minuteur);
			zone.classList.toggle('en-pause', calme || !visible);
			if (calme || !visible) { return; }
			minuteur = setTimeout(function () { montrer((n + 1) % vues.length); relancer(); }, 6500);
		}
		boutons.forEach(function (b, k) { b.addEventListener('click', function () { montrer(k); relancer(); }); });
		montrer(0);
		if ('IntersectionObserver' in window) {
			new IntersectionObserver(function (e) { visible = e[0].isIntersecting; relancer(); }, { threshold: 0.2 }).observe(zone);
		} else { relancer(); }
	});

	/* Proposition 6 : la grande photo des soins suit la carte survolée */
	document.querySelectorAll('[data-soins-photos]').forEach(function (zone) {
		var photos = zone.querySelectorAll('.p6-soins__photo img');
		var cartes = zone.querySelectorAll('[data-photo]');
		function montrer(i) {
			photos.forEach(function (p, k) { p.classList.toggle('est-active', k === i); });
			cartes.forEach(function (c, k) { c.classList.toggle('est-active', k === i); });
		}
		cartes.forEach(function (c) {
			var i = parseInt(c.getAttribute('data-photo'), 10);
			c.addEventListener('mouseenter', function () { montrer(i); });
			c.addEventListener('focusin', function () { montrer(i); });
		});
		montrer(0);
	});
})();
