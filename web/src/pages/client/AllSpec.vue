<script setup lang="ts">
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import { ref, onMounted } from "vue";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
import type { Specification } from "@/types";
import SimpleCard from "@/components/SimpleCard.vue";
import { ALL_SPEC } from "@/utils/urlPath";
const toast = useToast();
const router = useRouter();

const isLoading = ref<boolean>(false);
const specifications = ref<Specification[]>([]);

const items = [
  {
    title: "Trang chủ",
    disabled: false,
    to: "/",
  },
  {
    title: "Khám chuyên khoa",
    disabled: true,
    href: "breadcrumbs_link_1",
  },
];

onMounted(async () => {
  try {
    isLoading.value = true;
    const response = await api.get("/specifications/");
    specifications.value = response.data;
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
});
</script>

<template lang="pug">
v-container
  v-breadcrumbs.mb-3(:items="items")
    template(v-slot:prepend)
      v-icon mdi-home
  
  v-row(no-gutters, class="justify-start")
    v-col(cols="auto", v-for="spec in specifications", :key="spec.id")
      SimpleCard(:image="spec.image" :text="spec.name" :width="'250px'" :link="ALL_SPEC.path + '/' + spec.id")


</template>
