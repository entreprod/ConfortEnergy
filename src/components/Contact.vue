<template>
  <section id="contact" class="contact py-16">
    <v-container>
      <div class="text-center mb-10">
        <h2 class="secondary--text font-weight-bold section-title mb-3">
          Demandez votre devis gratuit
        </h2>
        <p class="grey--text text--darken-1 text-h6 font-weight-regular mx-auto section-lead">
          Décrivez votre projet, nous revenons vers vous rapidement.
        </p>
      </div>

      <v-row justify="center">
        <v-col cols="12" md="8" lg="7">
          <v-card class="pa-6 pa-sm-8" flat outlined>
            <v-form ref="form" v-model="valid" @submit.prevent="submit">
              <v-row>
                <v-col cols="12" sm="6">
                  <v-text-field
                    v-model="form.name"
                    label="Nom et prénom"
                    :rules="[rules.required]"
                    outlined
                    color="primary"
                  ></v-text-field>
                </v-col>
                <v-col cols="12" sm="6">
                  <v-text-field
                    v-model="form.phone"
                    label="Téléphone"
                    outlined
                    color="primary"
                  ></v-text-field>
                </v-col>
                <v-col cols="12">
                  <v-text-field
                    v-model="form.email"
                    label="Email"
                    :rules="[rules.required, rules.email]"
                    outlined
                    color="primary"
                  ></v-text-field>
                </v-col>
                <v-col cols="12">
                  <v-textarea
                    v-model="form.message"
                    label="Votre projet"
                    :rules="[rules.required]"
                    outlined
                    rows="4"
                    color="primary"
                  ></v-textarea>
                </v-col>
              </v-row>
              <div class="text-center">
                <v-btn
                  type="submit"
                  x-large
                  depressed
                  color="primary"
                  class="text-none font-weight-bold px-8"
                >
                  <v-icon left>mdi-send</v-icon>
                  Envoyer ma demande
                </v-btn>
              </div>
            </v-form>
          </v-card>
        </v-col>
      </v-row>
    </v-container>

    <v-snackbar v-model="snackbar" color="primary" timeout="5000">
      Merci ! Votre messagerie va s'ouvrir pour finaliser l'envoi.
    </v-snackbar>
  </section>
</template>

<script>
  // Adresse de réception des demandes de devis — à remplacer par l'adresse réelle.
  const CONTACT_EMAIL = 'contact@confortenergy.fr';

  export default {
    name: 'Contact',
    data: () => ({
      valid: false,
      snackbar: false,
      form: { name: '', phone: '', email: '', message: '' },
      rules: {
        required: v => !!v || 'Champ requis',
        email: v => /.+@.+\..+/.test(v) || 'Email invalide',
      },
    }),
    methods: {
      submit() {
        if (!this.$refs.form.validate()) return;
        const subject = encodeURIComponent(`Demande de devis — ${this.form.name}`);
        const body = encodeURIComponent(
          `Nom : ${this.form.name}\n` +
          `Téléphone : ${this.form.phone}\n` +
          `Email : ${this.form.email}\n\n` +
          `Projet :\n${this.form.message}`
        );
        this.snackbar = true;
        window.location.href = `mailto:${CONTACT_EMAIL}?subject=${subject}&body=${body}`;
      },
    },
  }
</script>

<style scoped>
  .contact { background: #f6f9f9; }
  .section-title { font-size: 2.4rem; }
  .section-lead { max-width: 560px; }
</style>
