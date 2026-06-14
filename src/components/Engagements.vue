<template>
  <section id="engagements" class="engagements py-16">
    <v-container>
      <v-row align="center">
        <v-col cols="12" md="5" class="mb-8 mb-md-0">
          <h2 class="white--text font-weight-bold section-title mb-4">
            Pourquoi choisir<br>Confort Energy ?
          </h2>
          <p class="engagements-lead mb-6">
            Un interlocuteur unique, des artisans qualifiés et un
            accompagnement de A à Z, y compris sur les aides financières.
          </p>
          <v-btn
            x-large
            depressed
            color="white"
            class="text-none font-weight-bold secondary--text"
            href="#contact"
          >
            Parlons de votre projet
          </v-btn>
        </v-col>

        <v-col cols="12" md="7">
          <v-row>
            <v-col
              v-for="item in items"
              :key="item.title"
              cols="12"
              sm="6"
            >
              <div class="d-flex align-start">
                <v-icon color="white" size="34" class="mr-4 mt-1">
                  {{ item.icon }}
                </v-icon>
                <div>
                  <h3 class="white--text font-weight-bold text-h6 mb-1">
                    {{ item.title }}
                  </h3>
                  <p class="engagements-text mb-0">{{ item.text }}</p>
                </div>
              </div>
            </v-col>
          </v-row>
        </v-col>
      </v-row>
    </v-container>
  </section>
</template>

<script>
  export default {
    name: 'Engagements',
    data: () => ({
      items: [
        {
          icon: 'mdi-file-document-check-outline',
          title: 'Devis gratuit',
          text: 'Une estimation claire et sans engagement pour votre projet.',
        },
        {
          icon: 'mdi-account-hard-hat-outline',
          title: 'Artisans qualifiés',
          text: 'Des équipes expérimentées et un travail soigné.',
        },
        {
          icon: 'mdi-shield-check-outline',
          title: 'Travaux garantis',
          text: 'Des prestations couvertes et un suivi de chantier rigoureux.',
        },
        {
          icon: 'mdi-hand-coin-outline',
          title: 'Aides & subventions',
          text: 'Accompagnement sur MaPrimeRénov\' et les dispositifs en vigueur.',
        },
      ],
    }),
  }
</script>

<style scoped>
  .engagements { background: #0d1b32; }
  .section-title { font-size: 2.4rem; line-height: 1.15; }
  .engagements-lead { color: rgba(255, 255, 255, 0.78); font-size: 1.1rem; max-width: 420px; }
  .engagements-text { color: rgba(255, 255, 255, 0.72); }
</style>
