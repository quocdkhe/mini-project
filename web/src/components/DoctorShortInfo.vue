<script setup lang="ts">
import { DOCTOR_DETAIL } from "@/utils/urlPath";
const props = defineProps<{
  id?: number;
  avatar: string;
  name: string;
  description: string;
  location: string;
  canShowMore: boolean;
}>();

const { avatar, name, description, location, canShowMore, id } = props;
</script>

<template lang="pug">
v-row
  v-col.d-flex.flex-column.align-center(cols="4")
    v-avatar(size="120")
      img(:src="avatar", alt="Doctor avatar", class="w-100 h-100 object-cover")
    v-btn.my-2.text-light-blue(v-if="canShowMore", :to="DOCTOR_DETAIL.path + '/' + id", variant="text") Xem thêm

  v-col(cols="8")
    .d-flex.flex-column
      h3.text-h6.font-weight-bold.text-light-blue {{ name }}
      p.my-2 {{ description }}
      .d-flex.align-center
        v-icon.mr-1(small) mdi-map-marker
        span {{ location }}
</template>

<style scoped>
.avatar-size {
  width: 100px;
  height: 100px;
}

.doctor-details {
  margin-left: 1rem;
  flex: 1;
}

.text-light-blue {
  color: #00bfff;
}
</style>
