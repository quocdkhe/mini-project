<script setup lang="ts">
defineProps<{
  name: string;
  link: string;
  address: string;
}>();
</script>

<template lang="pug">
.mt-4
  h4.text-subtitle-1.font-weight-bold ĐỊA CHỈ KHÁM
  a(
    :href="link", 
    class="text-decoration-none", 
    rel="noopener"
  ) {{ name }}
  p.mt-1 {{ address }}
</template>

<style lang="scss" scoped>
a {
  color: #00bfff;
}
</style>
