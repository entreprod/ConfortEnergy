<template>
  <div>
    <section class="page-head sand-bg">
      <v-container class="py-12 py-md-16 text-center">
        <div class="eyebrow accent--text mb-3" v-reveal>Avant / Après</div>
        <h1 class="display-font page-title secondary--text mb-4" v-reveal>Nos réalisations</h1>
        <p class="page-lead mx-auto" v-reveal>
          Glissez le curseur sur chaque image pour découvrir la transformation.
          Des intérieurs repensés pour plus de lumière, de confort et de caractère.
        </p>
      </v-container>
    </section>

    <section class="py-12 py-md-16 lin-bg">
      <v-container>
        <div v-for="(p, i) in projects" :key="p.title" class="mb-10 mb-md-16" v-reveal>
          <v-row align="center" :class="{ 'flex-md-row-reverse': i % 2 === 1 }">
            <v-col cols="12" md="7">
              <BeforeAfter
                :before="p.before"
                :after="p.after"
                :before-alt="p.title + ' avant rénovation'"
                :after-alt="p.title + ' après rénovation par Confort Energy'"
              />
            </v-col>
            <v-col cols="12" md="5" class="mt-6 mt-md-0" :class="i % 2 === 1 ? 'pr-md-10' : 'pl-md-10'">
              <div class="eyebrow accent--text mb-3">{{ p.tag }}</div>
              <h2 class="display-font project-title secondary--text mb-4">{{ p.title }}</h2>
              <p class="body-muted mb-5">{{ p.text }}</p>
              <div class="d-flex flex-wrap">
                <v-chip
                  v-for="t in p.tags"
                  :key="t"
                  small
                  outlined
                  color="primary"
                  class="mr-2 mb-2"
                >{{ t }}</v-chip>
              </div>
            </v-col>
          </v-row>
        </div>
      </v-container>
    </section>

    <section class="cta">
      <v-container class="py-16 text-center">
        <h2 class="display-font cta-title white--text mb-4" v-reveal>Votre intérieur sera le prochain</h2>
        <v-btn x-large depressed rounded color="white" class="text-none font-weight-bold primary--text px-8" to="/contact" v-reveal>
          Demander un devis gratuit
        </v-btn>
      </v-container>
    </section>
  </div>
</template>

<script>
import BeforeAfter from '../components/BeforeAfter.vue';

export default {
  name: 'Realisations',
  components: { BeforeAfter },
  data: () => ({
    projects: [
      {
        tag: 'Pièce de vie',
        title: 'Salon lumineux & chaleureux',
        text: 'Un séjour daté transformé en pièce de vie accueillante : nouvelles teintes, parquet, mobilier sur-mesure et éclairage repensé pour une ambiance enveloppante.',
        tags: ['Peinture', 'Parquet', 'Décoration', 'Éclairage'],
        before: require('../assets/rooms/salon-avant.svg'),
        after: require('../assets/rooms/salon-apres.svg'),
      },
      {
        tag: 'Cuisine',
        title: 'Cuisine ouverte sur-mesure',
        text: 'Réagencement complet, façades pétrole et plan de travail bois. Un espace fonctionnel et esthétique, ouvert sur la lumière naturelle.',
        tags: ['Agencement', 'Mobilier', 'Plomberie', 'Carrelage'],
        before: require('../assets/rooms/cuisine-avant.svg'),
        after: require('../assets/rooms/cuisine-apres.svg'),
      },
      {
        tag: 'Salle de bain',
        title: 'Salle de bain esprit spa',
        text: 'Carrelage clair, baignoire et finitions soignées pour une salle de bain apaisante, à la fois moderne et intemporelle.',
        tags: ['Carrelage', 'Sanitaires', 'Étanchéité', 'Déco'],
        before: require('../assets/rooms/sdb-avant.svg'),
        after: require('../assets/rooms/sdb-apres.svg'),
      },
    ],
  }),
};
</script>

<style scoped>
.page-head { padding-top: 70px; }
.page-title { font-size: 3rem; font-weight: 600; }
.page-lead { color: #5d564f; font-size: 1.15rem; max-width: 620px; }
.project-title { font-size: 2.1rem; font-weight: 600; }
.body-muted { color: #6b645c; font-size: 1.05rem; line-height: 1.6; }
.cta { background: #204f55; }
.cta-title { font-size: 2.4rem; font-weight: 600; }
@media (max-width: 600px) {
  .page-head { padding-top: 24px; }
  .page-title { font-size: 2.1rem; }
  .page-lead { font-size: 1.02rem; }
  .project-title { font-size: 1.6rem; }
  .body-muted { font-size: 1rem; }
}
</style>
