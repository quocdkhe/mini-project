<template lang="pug">
div.text-center.py-4.mx-6.cursor-pointer(@click="handleClick")
  v-avatar(size="200")
    v-img(:src="image", alt="Doctor Image")
  div.mt-2.font-weight-bold.text-body-1 {{ name }}
  div.text-subtitle-2.text-grey-darken-1 Đã đặt khám:  {{ bookings }}
</template>

<script setup lang="ts">
import { defineProps } from "vue";

const props = defineProps<{
  image: string;
  name: string;
  bookings: string;
  link?: string;
}>();

const handleClick = () => {
  if (props.link) {
    window.open(props.link, "_blank");
  }
};
</script>
