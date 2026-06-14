<template>
  <v-app>
    <AppBar />
    <v-main class="lin-bg">
      <router-view />
    </v-main>
    <AppFooter />
  </v-app>
</template>

<script>
import AppBar from './components/AppBar';
import AppFooter from './components/AppFooter';

export default {
  name: 'App',
  components: { AppBar, AppFooter },
};
</script>
