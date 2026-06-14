<template>
  <v-app>
    <AppBar/>
    <v-main>
      <Hero/>
      <Services/>
      <Engagements/>
      <Contact/>
    </v-main>
    <AppFooter/>
  </v-app>
</template>

<script>
import AppBar from './components/AppBar';
import Hero from './components/Hero';
import Services from './components/Services';
import Engagements from './components/Engagements';
import Contact from './components/Contact';
import AppFooter from './components/AppFooter';

export default {
  name: 'App',

  components: {
    AppBar,
    Hero,
    Services,
    Engagements,
    Contact,
    AppFooter,
  },
};
</script>
