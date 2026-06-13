<template>
  <v-container>
    <v-row class="text-center">

      <v-col class="my-6">
        <h1 class="display-2 my-10 secondary--text">
          Bienvenue sur <br> Confort Energy
        </h1>

        <p class="subtitle-1 primary--text font-weight-medium mb-2">
          Votre confort, notre métier
        </p>

        <p class="subheading font-weight-regular grey--text text--darken-1">
          Notre site Internet est actuellement en construction
        </p>
      </v-col>

      <v-col cols="12">
        <v-img
          :src="require('../assets/trowel.png')"
          alt="Rénovation et isolation du bâtiment"
          contain
          height="160"
        />
      </v-col>

    </v-row>
  </v-container>
</template>

<script>
  export default {
    name: 'HelloWorld',
  }
</script>
