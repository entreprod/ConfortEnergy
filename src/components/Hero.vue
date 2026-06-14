<template>
  <section id="accueil" class="hero">
    <v-container class="py-16">
      <v-row align="center">
        <v-col cols="12" md="7">
          <p class="primary--text font-weight-bold text-uppercase mb-2 hero-eyebrow">
            Votre confort, notre métier
          </p>
          <h1 class="secondary--text font-weight-bold hero-title mb-4">
            Rénovation &amp; Isolation<br>du bâtiment
          </h1>
          <p class="text-h6 font-weight-regular grey--text text--darken-2 mb-8 hero-sub">
            Confort Energy accompagne les particuliers et les professionnels
            dans tous leurs travaux de rénovation et d'isolation thermique —
            du devis jusqu'à la livraison.
          </p>
          <div class="d-flex flex-wrap">
            <v-btn
              x-large
              depressed
              color="primary"
              class="text-none font-weight-bold mr-4 mb-3"
              href="#contact"
            >
              <v-icon left>mdi-file-document-edit-outline</v-icon>
              Demander un devis
            </v-btn>
            <v-btn
              x-large
              outlined
              color="secondary"
              class="text-none font-weight-bold mb-3"
              href="#services"
            >
              Nos services
            </v-btn>
          </div>
        </v-col>

        <v-col cols="12" md="5" class="text-center">
          <v-img
            :src="require('../assets/logoce.png')"
            alt="Logo Confort Energy — rénovation et isolation"
            contain
            max-height="320"
            class="mx-auto"
          />
        </v-col>
      </v-row>
    </v-container>
  </section>
</template>

<script>
  export default {
    name: 'Hero',
  }
</script>

<style scoped>
  .hero {
    background:
      radial-gradient(circle at 85% 15%, rgba(32, 79, 85, 0.06), transparent 45%),
      linear-gradient(180deg, #f6f9f9 0%, #ffffff 100%);
  }
  .hero-eyebrow { letter-spacing: 2px; font-size: 0.95rem; }
  .hero-title { font-size: 3.2rem; line-height: 1.1; }
  .hero-sub { max-width: 560px; }
  @media (max-width: 600px) {
    .hero-title { font-size: 2.2rem; }
  }
</style>
