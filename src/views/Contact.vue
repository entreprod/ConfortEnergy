<template>
  <div>
    <section class="page-head sand-bg">
      <v-container class="py-12 py-md-16 text-center">
        <div class="eyebrow accent--text mb-3" v-reveal>Contact</div>
        <h1 class="display-font page-title secondary--text mb-4" v-reveal>Demandez votre devis gratuit</h1>
        <p class="page-lead mx-auto" v-reveal>
          Décrivez-nous votre projet : nous revenons vers vous rapidement
          avec des conseils et une estimation, sans engagement.
        </p>
      </v-container>
    </section>

    <section class="py-12 py-md-16 lin-bg">
      <v-container>
        <v-row>
          <v-col cols="12" md="5" class="mb-8 mb-md-0 pr-md-8" v-reveal>
            <h2 class="display-font info-title secondary--text mb-6">Parlons de votre intérieur</h2>

            <div class="d-flex align-start mb-6">
              <v-avatar color="primary" size="46" class="mr-4"><v-icon dark>mdi-email-outline</v-icon></v-avatar>
              <div>
                <div class="eyebrow accent--text mb-1">Email</div>
                <a href="mailto:contact@confortenergy.fr" class="info-link">contact@confortenergy.fr</a>
              </div>
            </div>

            <div class="d-flex align-start mb-6">
              <v-avatar color="primary" size="46" class="mr-4"><v-icon dark>mdi-map-marker-radius-outline</v-icon></v-avatar>
              <div>
                <div class="eyebrow accent--text mb-1">Zone d'intervention</div>
                <div class="secondary--text">Île-de-France &amp; alentours</div>
              </div>
            </div>

            <div class="d-flex align-start">
              <v-avatar color="primary" size="46" class="mr-4"><v-icon dark>mdi-clock-outline</v-icon></v-avatar>
              <div>
                <div class="eyebrow accent--text mb-1">Disponibilité</div>
                <div class="secondary--text">Lun – Sam, 8h – 19h</div>
              </div>
            </div>
          </v-col>

          <v-col cols="12" md="7" v-reveal>
            <v-card class="pa-6 pa-sm-8 form-card" flat>
              <v-form ref="form" @submit.prevent="submit">
                <v-row>
                  <v-col cols="12" sm="6">
                    <v-text-field v-model="form.name" label="Nom et prénom" :rules="[r.required]" outlined color="primary" />
                  </v-col>
                  <v-col cols="12" sm="6">
                    <v-text-field v-model="form.phone" label="Téléphone" outlined color="primary" />
                  </v-col>
                  <v-col cols="12">
                    <v-text-field v-model="form.email" label="Email" :rules="[r.required, r.email]" outlined color="primary" />
                  </v-col>
                  <v-col cols="12">
                    <v-select v-model="form.project" :items="projectTypes" label="Type de projet" outlined color="primary" />
                  </v-col>
                  <v-col cols="12">
                    <v-textarea v-model="form.message" label="Votre projet" :rules="[r.required]" outlined rows="4" color="primary" />
                  </v-col>
                </v-row>
                <v-btn type="submit" x-large depressed rounded color="primary" class="text-none font-weight-bold px-8">
                  <v-icon left>mdi-send</v-icon>
                  Envoyer ma demande
                </v-btn>
              </v-form>
            </v-card>
          </v-col>
        </v-row>
      </v-container>
    </section>

    <v-snackbar v-model="snackbar" color="primary" timeout="5000">
      Merci ! Votre messagerie va s'ouvrir pour finaliser l'envoi.
    </v-snackbar>
  </div>
</template>

<script>
const CONTACT_EMAIL = 'contact@confortenergy.fr';

export default {
  name: 'Contact',
  data: () => ({
    snackbar: false,
    form: { name: '', phone: '', email: '', project: '', message: '' },
    projectTypes: ['Décoration d\'intérieur', 'Rénovation intérieure', 'Isolation', 'Rénovation énergétique', 'Autre'],
    r: {
      required: (v) => !!v || 'Champ requis',
      email: (v) => /.+@.+\..+/.test(v) || 'Email invalide',
    },
  }),
  methods: {
    submit() {
      if (!this.$refs.form.validate()) return;
      const subject = encodeURIComponent(`Demande de devis — ${this.form.name}`);
      const body = encodeURIComponent(
        `Nom : ${this.form.name}\n` +
        `Téléphone : ${this.form.phone}\n` +
        `Email : ${this.form.email}\n` +
        `Type de projet : ${this.form.project}\n\n` +
        `Projet :\n${this.form.message}`
      );
      this.snackbar = true;
      window.location.href = `mailto:${CONTACT_EMAIL}?subject=${subject}&body=${body}`;
    },
  },
};
</script>

<style scoped>
.page-head { padding-top: 70px; }
.page-title { font-size: 3rem; font-weight: 600; }
.page-lead { color: #5d564f; font-size: 1.15rem; max-width: 600px; }
.info-title { font-size: 1.9rem; font-weight: 600; }
.info-link { color: #204f55 !important; font-weight: 600; }
.form-card {
  background: #fff;
  border-radius: 20px;
  box-shadow: 0 24px 60px rgba(43, 39, 36, 0.10);
}
@media (max-width: 600px) {
  .page-head { padding-top: 24px; }
  .page-title { font-size: 2.1rem; }
  .page-lead { font-size: 1.02rem; }
  .info-title { font-size: 1.6rem; }
}
</style>
