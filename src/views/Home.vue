<template>
  <div>
    <!-- HERO plein écran -->
    <section class="hero">
      <div class="hero-glow"></div>
      <v-container class="hero-content text-center">
        <div class="hero-eyebrow" v-reveal>Rénovation · Décoration · Isolation</div>
        <h1 class="display-font hero-title" v-reveal>
          Donnez une nouvelle vie<br class="d-none d-sm-block" /> à votre intérieur
        </h1>
        <p class="hero-sub mx-auto" v-reveal>
          Confort Energy transforme vos espaces en lieux beaux, sains et
          économes en énergie, de la première esquisse jusqu'à la dernière finition.
        </p>
        <div class="hero-cta d-flex flex-wrap justify-center" v-reveal>
          <v-btn x-large depressed rounded color="accent" class="text-none font-weight-bold px-8 white--text mb-3 mr-sm-4" to="/contact">
            Demander un devis
          </v-btn>
          <v-btn x-large outlined rounded class="text-none font-weight-bold px-8 mb-3 hero-ghost" to="/realisations">
            Voir nos réalisations
          </v-btn>
        </div>
      </v-container>
      <a href="#decouvrir" class="hero-scroll" aria-label="Défiler vers le bas">
        <svg class="hero-chevrons" viewBox="0 0 24 26" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path class="chev chev-1" d="M4 4 L12 12 L20 4" />
          <path class="chev chev-2" d="M4 12 L12 20 L20 12" />
        </svg>
      </a>
    </section>

    <!-- AVANT / APRÈS (juste après le hero) -->
    <section id="decouvrir" class="py-10 py-md-16 sand-bg">
      <v-container>
        <v-row align="end" class="mb-8">
          <v-col cols="12" md="8" v-reveal>
            <div class="eyebrow accent--text mb-3">Avant / Après</div>
            <h2 class="display-font section-title secondary--text mb-0">Des transformations qui parlent</h2>
          </v-col>
          <v-col cols="12" md="4" class="text-md-right" v-reveal>
            <v-btn outlined rounded color="primary" class="text-none font-weight-bold" to="/realisations">
              Toutes les réalisations
            </v-btn>
          </v-col>
        </v-row>
        <v-row>
          <v-col cols="12" md="6" v-reveal>
            <BeforeAfter
              :before="require('../assets/rooms/cuisine-avant.svg')"
              :after="require('../assets/rooms/cuisine-apres.svg')"
              before-alt="Cuisine avant rénovation, état initial daté"
              after-alt="Cuisine ouverte après rénovation par Confort Energy"
            />
            <div class="display-font text-h6 font-weight-bold secondary--text mt-4">Cuisine ouverte</div>
            <div class="body-muted">Réagencement, mobilier sur-mesure &amp; éclairage</div>
          </v-col>
          <v-col cols="12" md="6" v-reveal>
            <BeforeAfter
              :before="require('../assets/rooms/sdb-avant.svg')"
              :after="require('../assets/rooms/sdb-apres.svg')"
              before-alt="Salle de bain avant rénovation, état initial"
              after-alt="Salle de bain esprit spa après rénovation par Confort Energy"
            />
            <div class="display-font text-h6 font-weight-bold secondary--text mt-4">Salle de bain</div>
            <div class="body-muted">Carrelage, sanitaires &amp; ambiance spa</div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- STATS -->
    <section id="stats" class="stats-band">
      <v-container>
        <v-row>
          <v-col v-for="s in stats" :key="s.label" cols="12" sm="4" class="text-center py-6 py-sm-3" v-reveal>
            <div class="display-font stat-num primary--text">{{ s.num }}</div>
            <div class="stat-label">{{ s.label }}</div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- SERVICES -->
    <section class="py-10 py-md-16 sand-bg">
      <v-container>
        <div class="text-center mb-12" v-reveal>
          <div class="eyebrow accent--text mb-3">Ce que nous faisons</div>
          <h2 class="display-font section-title secondary--text">Un savoir-faire complet</h2>
        </div>
        <v-row>
          <v-col v-for="s in services" :key="s.title" cols="12" sm="6" md="3" v-reveal>
            <div class="service text-center px-3">
              <v-avatar color="primary" size="68" class="mb-5">
                <v-icon dark size="32">{{ s.icon }}</v-icon>
              </v-avatar>
              <h3 class="display-font text-h6 font-weight-bold secondary--text mb-2">{{ s.title }}</h3>
              <p class="body-muted mb-0">{{ s.text }}</p>
            </div>
          </v-col>
        </v-row>
        <div class="text-center mt-10" v-reveal>
          <v-btn text color="primary" class="text-none font-weight-bold" to="/services">
            Découvrir tous nos services
            <v-icon right>mdi-arrow-right</v-icon>
          </v-btn>
        </div>
      </v-container>
    </section>

    <!-- PROCESS -->
    <section class="py-10 py-md-16 lin-bg">
      <v-container>
        <div class="text-center mb-12" v-reveal>
          <div class="eyebrow accent--text mb-3">Notre méthode</div>
          <h2 class="display-font section-title secondary--text">Simple, du début à la fin</h2>
        </div>
        <v-row>
          <v-col v-for="(step, i) in process" :key="step.title" cols="12" sm="6" md="3" v-reveal>
            <div class="step">
              <div class="display-font step-num">0{{ i + 1 }}</div>
              <h3 class="display-font text-h6 font-weight-bold secondary--text mb-2">{{ step.title }}</h3>
              <p class="body-muted mb-0">{{ step.text }}</p>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <!-- CTA -->
    <section class="cta">
      <v-container class="py-12 py-md-16 text-center">
        <h2 class="display-font cta-title white--text mb-4" v-reveal>
          Et si on parlait de votre projet ?
        </h2>
        <p class="cta-sub mb-8 mx-auto" v-reveal>
          Un conseil, une estimation, une idée à concrétiser : le premier
          échange est gratuit et sans engagement.
        </p>
        <v-btn x-large depressed rounded color="white" class="text-none font-weight-bold primary--text px-8" to="/contact" v-reveal>
          Obtenir mon devis gratuit
        </v-btn>
      </v-container>
    </section>
  </div>
</template>

<script>
import BeforeAfter from '../components/BeforeAfter.vue';

export default {
  name: 'Home',
  components: { BeforeAfter },
  data: () => ({
    stats: [
      { num: '15+', label: "ans d'expérience" },
      { num: '200+', label: 'projets livrés' },
      { num: '100%', label: 'sur-mesure' },
    ],
    services: [
      { icon: 'mdi-sofa-outline', title: 'Décoration', text: 'Conception d\'ambiances, couleurs et mobilier sur-mesure.' },
      { icon: 'mdi-home-edit-outline', title: 'Rénovation', text: 'Pièces complètes, cloisons, sols et finitions soignées.' },
      { icon: 'mdi-home-thermometer-outline', title: 'Isolation', text: 'Combles, murs et planchers pour un confort durable.' },
      { icon: 'mdi-leaf', title: 'Énergie', text: 'Solutions performantes et éligibles aux aides.' },
    ],
    process: [
      { title: 'Échange', text: 'On écoute votre projet, vos envies et votre budget.' },
      { title: 'Conception', text: 'Plans, matières et devis détaillé, sans surprise.' },
      { title: 'Réalisation', text: 'Des artisans qualifiés et un chantier suivi de près.' },
      { title: 'Livraison', text: 'On vous remet un intérieur prêt à vivre, impeccable.' },
    ],
  }),
};
</script>

<style scoped>
/* ---------- HERO ---------- */
.hero {
  position: relative;
  margin-top: -78px;
  min-height: 100vh;
  min-height: 100svh;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  color: #fff;
  background:
    radial-gradient(130% 90% at 50% -10%, rgba(194, 114, 78, 0.22) 0%, rgba(194, 114, 78, 0) 48%),
    linear-gradient(168deg, #15373c 0%, #1d4a51 46%, #1c2c2c 100%);
}
.hero-glow {
  position: absolute;
  inset: 0;
  background: radial-gradient(60% 50% at 50% 118%, rgba(110, 139, 106, 0.20) 0%, rgba(110, 139, 106, 0) 70%);
  pointer-events: none;
}
.hero-content {
  position: relative;
  z-index: 1;
  max-width: 880px;
  padding-top: 90px;
  padding-bottom: 40px;
}
.hero-eyebrow {
  font-family: 'Inter', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.34em;
  font-size: 0.78rem;
  font-weight: 600;
  color: #e7b89e;
  margin-bottom: 30px;
}
.hero-title {
  font-size: clamp(2.5rem, 7vw, 4.6rem);
  line-height: 1.08;
  font-weight: 600;
  letter-spacing: -0.01em;
  margin: 0 auto 34px;
  text-shadow: 0 2px 30px rgba(0, 0, 0, 0.25);
}
.hero-sub {
  font-size: clamp(1.05rem, 2.4vw, 1.3rem);
  line-height: 1.6;
  color: rgba(255, 255, 255, 0.82);
  max-width: 560px;
  margin: 0 auto 46px;
}
.hero-ghost {
  color: #fff !important;
  border-color: rgba(255, 255, 255, 0.55) !important;
}
.hero-scroll {
  position: absolute;
  bottom: 30px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 1;
  line-height: 0;
}
.hero-chevrons {
  width: 30px;
  height: 32px;
  display: block;
  animation: chevDrop 1.6s ease-in-out infinite;
}
.hero-chevrons .chev {
  stroke: #C2724E;
  stroke-width: 2.4;
  stroke-linecap: round;
  stroke-linejoin: round;
}
.chev-1 { animation: chevFlow 1.6s ease-in-out infinite; }
.chev-2 { animation: chevFlow 1.6s ease-in-out infinite 0.22s; }
@keyframes chevDrop {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(4px); }
}
@keyframes chevFlow {
  0%, 100% { opacity: 0.3; }
  50% { opacity: 1; }
}

/* ---------- STATS ---------- */
.stats-band {
  background: #faf6f0;
  border-bottom: 1px solid rgba(43, 39, 36, 0.06);
  padding: 32px 0;
}
.stat-num { font-size: 2.8rem; font-weight: 700; line-height: 1; }
.stat-label { font-size: 0.9rem; color: #8a8178; margin-top: 6px; }

/* ---------- SECTIONS ---------- */
.section-title { font-size: 2.6rem; font-weight: 600; }
.body-muted { color: #6b645c; }
.service { transition: transform 0.25s ease; }
.service:hover { transform: translateY(-6px); }
.step { padding-right: 16px; }
.step-num { font-size: 2.6rem; font-weight: 700; color: #C2724E; line-height: 1; margin-bottom: 12px; }
.cta { background: #204f55; }
.cta-title { font-size: 2.6rem; font-weight: 600; }
.cta-sub { color: rgba(255,255,255,0.8); font-size: 1.15rem; max-width: 540px; }

@media (max-width: 600px) {
  .hero-content {
    padding-top: 88px;
    padding-bottom: 70px;
  }
  .hero-eyebrow {
    font-size: 0.66rem;
    letter-spacing: 0.2em;
    margin-bottom: 28px;
  }
  .hero-title {
    font-size: 2.1rem;
    line-height: 1.16;
    margin: 0 auto 32px;
    max-width: 290px;
  }
  .hero-sub {
    font-size: 0.98rem;
    line-height: 1.6;
    margin: 0 auto 40px;
    max-width: 330px;
  }
  .hero-scroll { bottom: calc(18px + env(safe-area-inset-bottom)); }
  .hero-cta .v-btn { width: 100%; margin-right: 0 !important; }
  .stat-num { font-size: 2.4rem; }
  .section-title { font-size: 1.85rem; }
  .cta-title { font-size: 1.75rem; }
  .cta-sub { font-size: 1.02rem; }
}
</style>
