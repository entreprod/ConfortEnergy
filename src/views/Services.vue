<template>
  <div>
    <section class="page-head sand-bg">
      <v-container class="py-12 py-md-16 text-center">
        <div class="eyebrow accent--text mb-3" v-reveal>Nos expertises</div>
        <h1 class="display-font page-title secondary--text mb-4" v-reveal>Des services pensés pour vous</h1>
        <p class="page-lead mx-auto" v-reveal>
          Un interlocuteur unique pour l'ensemble de votre projet, de la
          conception décorative aux travaux d'isolation et de rénovation énergétique.
        </p>
      </v-container>
    </section>

    <section class="py-12 py-md-16 lin-bg">
      <v-container>
        <div v-for="(s, i) in services" :key="s.title" class="mb-10 mb-md-12" v-reveal>
          <v-row align="center" :class="{ 'flex-md-row-reverse': i % 2 === 1 }">
            <v-col cols="12" md="6">
              <div class="service-visual" :style="{ background: s.bg }">
                <v-icon size="92" color="white">{{ s.icon }}</v-icon>
              </div>
            </v-col>
            <v-col cols="12" md="6" class="mt-6 mt-md-0" :class="i % 2 === 1 ? 'pr-md-10' : 'pl-md-10'">
              <div class="display-font service-num">0{{ i + 1 }}</div>
              <h2 class="display-font service-title secondary--text mb-4">{{ s.title }}</h2>
              <p class="body-muted mb-5">{{ s.text }}</p>
              <div v-for="point in s.points" :key="point" class="d-flex align-center mb-2">
                <v-icon color="primary" small class="mr-3">mdi-check-circle</v-icon>
                <span class="secondary--text">{{ point }}</span>
              </div>
            </v-col>
          </v-row>
        </div>
      </v-container>
    </section>

    <section class="cta">
      <v-container class="py-16 text-center">
        <h2 class="display-font cta-title white--text mb-4" v-reveal>Un projet en tête ?</h2>
        <v-btn x-large depressed rounded color="white" class="text-none font-weight-bold primary--text px-8" to="/contact" v-reveal>
          Parlons-en — devis gratuit
        </v-btn>
      </v-container>
    </section>
  </div>
</template>

<script>
export default {
  name: 'Services',
  data: () => ({
    services: [
      {
        icon: 'mdi-sofa-outline',
        title: 'Décoration d\'intérieur',
        text: 'Nous concevons des ambiances qui vous ressemblent : harmonie des couleurs, choix des matières, mobilier et agencement sur-mesure pour sublimer chaque pièce.',
        points: ['Conseil couleurs & matières', 'Mobilier sur-mesure', 'Mise en lumière', 'Planches d\'ambiance'],
        bg: 'linear-gradient(135deg, #C2724E, #A85f3d)',
      },
      {
        icon: 'mdi-home-edit-outline',
        title: 'Rénovation intérieure',
        text: 'De la pièce unique à l\'appartement complet : démolition, cloisons, sols, peinture et finitions. Un chantier maîtrisé, propre et livré dans les délais.',
        points: ['Réagencement d\'espaces', 'Sols & revêtements', 'Peinture & enduits', 'Menuiserie'],
        bg: 'linear-gradient(135deg, #204F55, #173a3f)',
      },
      {
        icon: 'mdi-home-thermometer-outline',
        title: 'Isolation thermique',
        text: 'Combles, murs et planchers : nous renforçons l\'isolation de votre logement pour un confort optimal été comme hiver, et des factures allégées.',
        points: ['Isolation des combles', 'Murs & planchers', 'Confort acoustique', 'Matériaux durables'],
        bg: 'linear-gradient(135deg, #6E8B6A, #54704f)',
      },
      {
        icon: 'mdi-leaf',
        title: 'Rénovation énergétique',
        text: 'Des solutions globales et performantes, avec un accompagnement sur les aides en vigueur pour réduire la consommation de votre logement.',
        points: ['Bilan énergétique', 'Accompagnement aides', 'Solutions performantes', 'Suivi des résultats'],
        bg: 'linear-gradient(135deg, #2B2724, #1a1715)',
      },
    ],
  }),
};
</script>

<style scoped>
.page-head { padding-top: 70px; }
.page-title { font-size: 3rem; font-weight: 600; }
.page-lead { color: #5d564f; font-size: 1.15rem; max-width: 640px; }
.service-visual {
  border-radius: 20px;
  aspect-ratio: 10 / 7;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 24px 60px rgba(43, 39, 36, 0.16);
}
.service-num { font-size: 1.4rem; font-weight: 700; color: #C2724E; }
.service-title { font-size: 2.1rem; font-weight: 600; }
.body-muted { color: #6b645c; font-size: 1.05rem; line-height: 1.6; }
.cta { background: #204f55; }
.cta-title { font-size: 2.4rem; font-weight: 600; }
@media (max-width: 600px) {
  .page-head { padding-top: 24px; }
  .page-title { font-size: 2.1rem; }
  .page-lead { font-size: 1.02rem; }
  .service-title { font-size: 1.6rem; }
  .body-muted { font-size: 1rem; }
  .service-visual { aspect-ratio: 16 / 10; }
}
</style>
