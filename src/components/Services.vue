<template>
  <section id="services" class="py-16">
    <v-container>
      <div class="text-center mb-12">
        <h2 class="secondary--text font-weight-bold section-title mb-3">
          Nos services
        </h2>
        <p class="grey--text text--darken-1 text-h6 font-weight-regular mx-auto section-lead">
          Une expertise complète pour améliorer le confort et la performance
          énergétique de votre logement.
        </p>
      </div>

      <v-row>
        <v-col
          v-for="service in services"
          :key="service.title"
          cols="12"
          sm="6"
          md="3"
        >
          <v-card class="service-card pa-6 text-center fill-height" flat outlined>
            <v-avatar color="primary" size="64" class="mb-4">
              <v-icon dark size="32">{{ service.icon }}</v-icon>
            </v-avatar>
            <h3 class="secondary--text font-weight-bold text-h6 mb-2">
              {{ service.title }}
            </h3>
            <p class="grey--text text--darken-1 mb-0">
              {{ service.text }}
            </p>
          </v-card>
        </v-col>
      </v-row>
    </v-container>
  </section>
</template>

<script>
  export default {
    name: 'Services',
    data: () => ({
      services: [
        {
          icon: 'mdi-home-thermometer-outline',
          title: 'Isolation thermique',
          text: 'Combles, murs et planchers : réduisez vos pertes de chaleur et vos factures d\'énergie.',
        },
        {
          icon: 'mdi-home-edit-outline',
          title: 'Rénovation intérieure',
          text: 'Peinture, cloisons, sols et finitions pour transformer et moderniser vos espaces.',
        },
        {
          icon: 'mdi-home-roof',
          title: 'Toiture & charpente',
          text: 'Réfection, étanchéité et entretien de toiture pour un bâti durable et protégé.',
        },
        {
          icon: 'mdi-leaf',
          title: 'Rénovation énergétique',
          text: 'Solutions globales et éligibles aux aides pour un logement plus performant.',
        },
      ],
    }),
  }
</script>

<style scoped>
  .section-title { font-size: 2.4rem; }
  .section-lead { max-width: 640px; }
  .service-card {
    border-color: #e3e9e9 !important;
    border-radius: 16px;
    transition: box-shadow .2s ease, transform .2s ease;
  }
  .service-card:hover {
    box-shadow: 0 12px 28px rgba(13, 27, 50, 0.10) !important;
    transform: translateY(-4px);
  }
</style>
