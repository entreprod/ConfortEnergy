<template>
  <div>
    <!-- HERO -->
    <section class="hero lin-bg">
      <v-container class="py-12 py-md-16">
        <v-row align="center">
          <v-col cols="12" md="6" class="pr-md-10">
            <div class="eyebrow accent--text mb-5" v-reveal>Votre confort, notre métier</div>
            <h1 class="display-font hero-title secondary--text mb-6" v-reveal>
              Donnez une nouvelle vie à votre intérieur
            </h1>
            <p class="hero-sub mb-8" v-reveal>
              Rénovation, décoration et isolation. Confort Energy transforme
              vos espaces en lieux beaux, sains et économes en énergie —
              de la première esquisse jusqu'à la dernière finition.
            </p>
            <div class="d-flex flex-wrap hero-cta" v-reveal>
              <v-btn x-large depressed rounded color="primary" class="text-none font-weight-bold mr-4 mb-3 px-7" to="/contact">
                Demander un devis
              </v-btn>
              <v-btn x-large outlined rounded color="secondary" class="text-none font-weight-bold mb-3 px-7" to="/realisations">
                Voir nos réalisations
              </v-btn>
            </div>
            <div class="d-flex align-center mt-8 hero-stats" v-reveal>
              <div class="mr-8">
                <div class="display-font text-h4 font-weight-bold primary--text">15+</div>
                <div class="stat-label">ans d'expérience</div>
              </div>
              <div class="mr-8">
                <div class="display-font text-h4 font-weight-bold primary--text">200+</div>
                <div class="stat-label">projets livrés</div>
              </div>
              <div>
                <div class="display-font text-h4 font-weight-bold primary--text">100%</div>
                <div class="stat-label">sur-mesure</div>
              </div>
            </div>
          </v-col>

          <v-col cols="12" md="6" v-reveal>
            <BeforeAfter
              :before="require('../assets/rooms/salon-avant.svg')"
              :after="require('../assets/rooms/salon-apres.svg')"
              before-alt="Salon avant rénovation par Confort Energy"
              after-alt="Salon après rénovation et décoration par Confort Energy"
            />
            <p class="text-center caption-muted mt-3">
              Glissez le curseur — salon rénové &amp; redécoré
            </p>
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

    <!-- REALISATIONS PREVIEW -->
    <section class="py-10 py-md-16 sand-bg">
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
              before-alt="Cuisine avant rénovation"
              after-alt="Cuisine après rénovation par Confort Energy"
            />
            <div class="display-font text-h6 font-weight-bold secondary--text mt-4">Cuisine ouverte</div>
            <div class="body-muted">Réagencement, mobilier sur-mesure &amp; éclairage</div>
          </v-col>
          <v-col cols="12" md="6" v-reveal>
            <BeforeAfter
              :before="require('../assets/rooms/sdb-avant.svg')"
              :after="require('../assets/rooms/sdb-apres.svg')"
              before-alt="Salle de bain avant rénovation"
              after-alt="Salle de bain après rénovation par Confort Energy"
            />
            <div class="display-font text-h6 font-weight-bold secondary--text mt-4">Salle de bain</div>
            <div class="body-muted">Carrelage, sanitaires &amp; ambiance spa</div>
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
.hero { padding-top: 64px; }
.hero-title { font-size: 3.5rem; line-height: 1.06; font-weight: 600; }
.hero-sub { font-size: 1.18rem; line-height: 1.6; color: #5d564f; max-width: 520px; }
.stat-label { font-size: 0.82rem; color: #8a8178; }
.caption-muted { color: #8a8178; font-size: 0.86rem; }
.section-title { font-size: 2.6rem; font-weight: 600; }
.body-muted { color: #6b645c; }
.service { transition: transform 0.25s ease; }
.service:hover { transform: translateY(-6px); }
.step { padding-right: 16px; }
.step-num { font-size: 2.6rem; font-weight: 700; color: #C2724E; line-height: 1; margin-bottom: 12px; }
.cta { background: #204f55; }
.cta-title { font-size: 2.6rem; font-weight: 600; }
.cta-sub { color: rgba(255,255,255,0.8); font-size: 1.15rem; max-width: 540px; }
@media (max-width: 960px) {
  .hero { padding-top: 8px; }
}
@media (max-width: 600px) {
  .hero { padding-top: 0; }
  .hero-title { font-size: 2.3rem; }
  .hero-sub { font-size: 1.05rem; }
  .section-title { font-size: 1.85rem; }
  .cta-title { font-size: 1.75rem; }
  .cta-sub { font-size: 1.02rem; }
  .hero-cta { flex-direction: column; align-items: stretch; }
  .hero-cta .v-btn { width: 100%; margin-right: 0 !important; }
  .hero-stats { justify-content: space-between; }
  .hero-stats > div { margin-right: 0 !important; }
}
</style>
