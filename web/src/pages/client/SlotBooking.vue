<script setup lang="ts">
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import { ref, onMounted, reactive } from "vue";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
const toast = useToast();
const router = useRouter();

const slotId = router.currentRoute.value.params.id;

interface SlotDetail {
  doctor_name: string;
  doctor_avatar: string; // URL string
  time_start: string; // Format "HH:mm:ss"
  time_end: string; // Format "HH:mm:ss"
  price: number;
  date: string; // Format "YYYY-MM-DD"
  clinic_name: string;
  clinic_address: string;
}

const reasonForVisiting = ref<string>("");
const paymentMethod = ref<string>("at_facility");
const slotDetail = ref<SlotDetail>();
const breadcrumbs = ref([
  {
    title: "Trang chủ",
    disabled: false,
    to: "/",
  },
  {
    title: "Đặt lịch khám bệnh",
    disabled: true,
    to: "",
  },
]);

onMounted(async () => {
  try {
    const response = await api.get(`/slots/${slotId}`);
    slotDetail.value = response.data;
  } catch (error: any) {
    handleException(toast, error, router);
  }
});

function buildPayload() {
  return {
    slot_id: Number.parseInt(slotId.toString()),
    reason_for_visiting: reasonForVisiting.value,
  };
}

const submitBooking = async () => {
  try {
    const payload = buildPayload();
    console.log(payload);
    await api.post(`/appointments/`, payload);
    router.push("/cam-on");
    toast.success("Đặt lịch thành công");
  } catch (error: any) {
    handleException(toast, error, router);
  }
};
</script>

<template lang="pug">

v-container
  v-breadcrumbs(:items="breadcrumbs")
    template(v-slot:prepend)
      v-icon mdi-home

div.background-gray
  v-container
    v-row(v-if="slotDetail" ,no-gutters align="center")
      // Avatar
      v-col(cols="auto")
        v-avatar(size="100")
          v-img(:src="slotDetail.doctor_avatar") 

      // Content
      v-col.pl-4()
        .text-subtitle-1.font-weight-bold ĐẶT LỊCH KHÁM

        a.text-blue.text-decoration-none {{ slotDetail.doctor_name }}

        .d-flex.align-center.mt-2
          v-icon.mr-1 mdi-calendar
          span {{ slotDetail.time_start.slice(0,5) }} – {{ slotDetail.time_end.slice(0,5) }}  –  {{ slotDetail.date }}

        .d-flex.align-center.mt-1
          v-icon.mr-1 mdi-map-marker
          div
            div.font-weight-medium {{ slotDetail.clinic_name }}
            div {{ slotDetail.clinic_address }}

v-container
  v-form(@submit.prevent="submitBooking")
    v-row
      v-col(cols="12")
        label.v-label.text-subtitle-1.font-weight-semibold Lí do khám
        v-textarea(
          v-model="reasonForVisiting"
          placeholder="Lí do khám bệnh"
          rows="5"
          density="compact"
        )

    v-row
      v-col(cols="12")
        label.v-label.text-blue Hình thức thanh toán
        v-radio-group(v-model="paymentMethod")
          v-radio(
            label="Thanh toán tại các cơ sở y tế"
            value="at_facility"
            color="blue"
          )
          v-radio(
            label="Thanh toán qua ví điện tử VNPay"
            value="vnpay"
            color="blue"
            disabled
          )

    v-container.background-gray(v-if="slotDetail")
      v-row(dense)
        v-col.text-grey-darken-1(cols="6") Giá khám
        v-col.text-right(cols="6") {{ slotDetail.price?.toLocaleString() }}đ
      v-row(dense)
        v-col.text-grey-darken-1(cols="6") Phí đặt lịch
        v-col.text-right(cols="6") Miễn phí
      v-divider.mb-2.mt-2
      v-row.mt-2(dense)
        v-col.text-subtitle-1.font-weight-bold(cols="6") Tổng cộng
        v-col.text-right.text-subtitle-1.font-weight-bold(cols="6") {{ slotDetail.price?.toLocaleString() }}đ  

    v-alert.mt-6(
      density="compact"
      type="info"
      variant="tonal"
      border="start"
      elevation="0"
    )
      template(v-slot:title)
        div.font-weight-bold LƯU Ý
      ul.pl-0.note-section
        li.mb-1 Thông tin anh/chị cung cấp sẽ được sử dụng làm hồ sơ khám bệnh, khi điền thông tin anh/chị vui lòng:
        li.ml-4.mb-1 &bull; Ghi rõ họ và tên, viết hoa những chữ cái đầu tiên, ví dụ: Trần Văn Phú
        li.ml-4 &bull; Điền đầy đủ, đúng và vui lòng kiểm tra lại thông tin trước khi ấn "Xác nhận"

    v-row.mt-8
      v-col(cols="12")
        v-btn(
          color="blue"
          type="submit"
          block
          size="large"
        ) XÁC NHẬN ĐẶT KHÁM
</template>

<style lang="scss" scoped>
.background-gray {
  background-color: #f5f5f5;
}

.note-section {
  list-style-type: none;
  font-size: 0.875rem;
}
</style>
