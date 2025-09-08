<script setup lang="ts">
import { computed } from "vue";
import { useRouter } from "vue-router";
const router = useRouter();
const props = defineProps<{
  image: string;
  text: string;
  width?: string;
  link?: string;
}>();

const cardStyle = computed(() => ({
  borderRadius: "16px",
  boxShadow: "0 0 4px rgba(0,0,0,0.2)",
  maxWidth: props.width || "200px",
}));

const handleClick = () => {
  if (props.link) {
    router.push(props.link);
  }
};
</script>

<template lang="pug">
v-card.d-flex.flex-column.align-center.ma-4(
  :style="cardStyle",
  @click="handleClick",
  class="cursor-pointer"
)
  v-img(:src="image", width="300", height="150", cover)
  div.mt-2.text-center.font-weight-bold {{ text }}
</template>
